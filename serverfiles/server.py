"""HTTP server: TLS-aware ThreadingHTTPServer + request dispatcher."""
import hashlib
import json
import os
import re
import shutil
import socket
import ssl
import time
import msgpack

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from .config import (
    _HERE,
    CERT_FILE,
    KEY_FILE,
    HOST,
    PORT,
    SKEL_SRCDIR,
    STREAMING_DIR,
    VIDEO_FALLBACKS,
    MOCK_VIDEO_LANGUAGE_FALLBACK,
)
from .auth import resolve_auth
from .quests import quest_manager
from .users import set_current_user, set_request_context, quest_token, cur
from .utils import now, log_event, MockApiError
from .routes import ROUTES

from .ssl_cert import ensure_cert


# ── TLS context ────────────────────────────────────────────────────────────────
_ssl_ctx: ssl.SSLContext | None = None

# Paths whose config/state errors are reported as a 500 instead of crashing the handler
QUEST_PATHS = ("/api/quest/enter", "/api/tutorial/quest-enter", "/api/quest/clear")
# Paths that always get the mock bearer, even with clearable quests enabled
QUEST_BOOTSTRAP_PATHS = (
    "/api/boot/asset-bundle",
    "/api/boot/top",
    "/api/steam-payment/authenticate",
)


# ── Handler ────────────────────────────────────────────────────────────────────
class MockHandler(BaseHTTPRequestHandler):

    def parse_request(self):
        ok = super().parse_request()
        if not ok:
            log_event({
                "t": time.strftime("%H:%M:%S"),
                "bad": self.raw_requestline[:80].hex(),
            })
        return ok

    # ── single dispatch for all verbs ─────────────────────────────────────────
    def _handle(self):
        u = urlparse(self.path)
        n = int(self.headers.get("Content-Length") or 0)

        contentType = self.headers.get("Content-Type", "")
        body = self.rfile.read(n) if n else b""
        dec = None
        if body:
            if contentType == "application/json":
                dec = body.decode("utf-8", errors="replace")
                dec = json.loads(dec)

            elif contentType == "application/msgpack":
                try:
                    dec = msgpack.unpackb(body, raw=False)
                except Exception:
                    dec = body[:200].hex()

            else:
                log_event({"api_error": u.path, "status": 400, "message": f"Unsupported Content-Type: {contentType}"})
                data = msgpack.packb(
                    {"message": "Unsupported Content-Type", "code": 400, "type": 0},
                    use_bin_type=True,
                )
                self.send_response(400)
                self.send_header("Content-Type", "application/msgpack")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

        # ── log ──────────────────────────────────────────────────────────────
        log_event({
            "t": time.strftime("%H:%M:%S"),
            "m": self.command,
            "path": u.path,
            "q": u.query,
            "hdr": self.headers,
            "body": dec,
        })

        # ── local fallback for language-specific videos ──────────────────────
        if self._serve_video_fallback(u.path):
            return

        # ── auth / user resolution ───────────────────────────────────────────
        ticket = None
        if u.path == "/api/steam-payment/authenticate" and isinstance(dec, dict):
            ticket = dec.get("ticket", "")

        try:
            auth = resolve_auth(
                ticket,
                self.headers.get("Authorization", ""),
                self.headers.get("User-Token"),
            )
        except (OSError, ValueError, KeyError) as e:
            log_event({"account_error": str(e)})
            data = msgpack.packb(
                {"message": "Mock account state unavailable", "code": 500, "type": 0},
                use_bin_type=True,
            )
            self.send_response(500)
            self.send_header("Content-Type", "application/msgpack")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        
        user = auth.user
        set_current_user(user)
        set_request_context(
            verified_user=auth.verified_user,
            quest_token=auth.quest_token,
            idempotency_key=self.headers.get("Idempotency-Key"),
            request_hash=hashlib.sha256(body).hexdigest(),
        )

        # ── route ────────────────────────────────────────────────────────────
        if u.path.startswith("/api/sns/login-"):
            out, code = {}, 200
        elif u.path in ROUTES:
            try:
                out, code = ROUTES[u.path](u.query, dec), 200
            except MockApiError as e:
                out, code = {"message": str(e), "code": e.status, "type": 0}, e.status
                log_event({"api_error": u.path, "status": code, "message": str(e)})
            except (OSError, ValueError, KeyError) as e:
                if u.path not in QUEST_PATHS:
                    raise
                out, code = {"message": "Quest configuration or state error", "code": 500, "type": 0}, 500
                log_event({"api_error": u.path, "status": code, "error": str(e)})
        else:
            out, code = self._fallback(u.path)

        # ── serialise ────────────────────────────────────────────────────────
        data = msgpack.packb(out, use_bin_type=True)
        self.send_response(code)
        self.send_header("Content-Type", "application/msgpack")
        if u.path == "/api/quest/enter" or u.path == "/api/monster-index/top":
            self.send_header("AssetBundle-Manifest", "local_latest")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("x-server-time", str(now()))
        # With clearable quests the real quest token is echoed back;
        # the mock bearer is only sent where the client needs one to bootstrap.
        if quest_token():
            self.send_header("Authorization", "Bearer " + quest_token())
        elif not quest_manager.tracking_enabled or u.path in QUEST_BOOTSTRAP_PATHS:
            self.send_header("Authorization", "Bearer mocktoken1234567890")
        self.send_header("user-token", (user or {}).get("token", "mocktoken1234567890"))
        self.end_headers()
        self.wfile.write(data)

    def _serve_video_fallback(self, path: str) -> bool:
        """Serve a local mp4 for known language-specific videos. True if handled."""
        fallback = VIDEO_FALLBACKS.get(path)
        if not (self.command == "GET" and fallback and MOCK_VIDEO_LANGUAGE_FALLBACK):
            return False
        try:
            video = open(os.path.join(STREAMING_DIR, fallback), "rb")
        except OSError as e:
            log_event({"video_fallback_error": path, "error": str(e)})
            self.send_error(
                404 if isinstance(e, FileNotFoundError) else 500,
                "Fallback video unavailable",
            )
            return True
        with video:
            log_event({"video_fallback": path, "source": fallback})
            self.send_response(200)
            self.send_header("Content-Type", "video/mp4")
            self.send_header("Content-Length", str(os.fstat(video.fileno()).st_size))
            self.end_headers()
            shutil.copyfileobj(video, self.wfile, 1024 * 1024)
        return True

    def _fallback(self, path: str):
        """
        If the path is not explicitly mocked, try to generate a default
        response from the .cs model (same behaviour as the original).
        """
        from . import skel  # local to serverfiles dir

        if not path.startswith("/api/"):
            return {"message": "not mocked", "code": 404, "type": 0}, 404

        # /api/foo/bar-baz  ->  FooBarBazResponse
        model = (
            "".join(p[:1].upper() + p[1:] for p in re.split(r"[/\-]", path[5:]))
            + "Response"
        )
        if model and os.path.exists(os.path.join(SKEL_SRCDIR, model + ".cs")):
            try:
                out = skel.default(model)
                log_event({"fallback": model})
                return out, 200
            except Exception:
                pass
        return {"message": "not mocked", "code": 404, "type": 0}, 404

    # ── verb aliases ─────────────────────────────────────────────────────────
    do_GET = do_POST = do_PUT = do_DELETE = _handle

    def log_message(self, *a):  # silence default stderr logging
        pass


# ── Server class (TLS per-connection detection) ──────────────────────────────
class MockServer(ThreadingHTTPServer):
    """Peek the first byte: 0x16 → TLS, otherwise plaintext."""

    def get_request(self):
        s, addr = super().get_request()
        if _ssl_ctx is not None:
            try:
                s.settimeout(5)
                if s.recv(1, socket.MSG_PEEK) == b"\x16":
                    s = _ssl_ctx.wrap_socket(s, server_side=True)
            except Exception as e:
                log_event({"tls_err": str(e)})
        return s, addr


def start(host: str = HOST, port: int = PORT) -> None:
    ensure_cert(
        CERT_FILE,
        KEY_FILE
    )

    global _ssl_ctx
    try:
        _ssl_ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        _ssl_ctx.minimum_version = ssl.TLSVersion.TLSv1
        _ssl_ctx.set_ciphers("ALL:@SECLEVEL=0")
        _ssl_ctx.load_cert_chain(CERT_FILE, KEY_FILE)
    except (OSError, ssl.SSLError):
        _ssl_ctx = None

    srv = MockServer((host, port), MockHandler)
    print(f"[mock-server] listening on {host}:{port} (TLS={'on' if _ssl_ctx else 'off'})")
    print(f"[mock-server] read path {_HERE}")

    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("[mock-server] shutting down")
        srv.server_close()
