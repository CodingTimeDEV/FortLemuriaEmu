"""User persistence: in-memory + JSON-file backed user store."""
import json
import os
import hashlib
import secrets
import tempfile
import threading

from .config import USERS_FILE
from .utils import now

_lock = threading.Lock()
_cur = threading.local()  # thread-local acting user


# ── File I/O ───────────────────────────────────────────────────────────────────
def _load_users() -> dict:
    """A missing file means "no users yet"; a corrupt file raises ValueError."""
    try:
        with open(USERS_FILE, encoding="utf-8") as f:
            users = json.load(f)
    except FileNotFoundError:
        return {}
    if not isinstance(users, dict) or any(not isinstance(u, dict) for u in users.values()):
        raise ValueError("Account data must be an object containing account objects")
    return users


def _save_users(u: dict) -> None:
    """Atomic write (temp file + fsync + replace) so a crash can't corrupt users.json."""
    name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=os.path.dirname(USERS_FILE), delete=False
        ) as f:
            name = f.name
            json.dump(u, f, indent=1)
            f.flush()
            os.fsync(f.fileno())
        os.replace(name, USERS_FILE)
        name = None
    finally:
        if name is not None and os.path.exists(name):
            os.unlink(name)


# ── CRUD ───────────────────────────────────────────────────────────────────────
def get_or_create_user(steam_id: str) -> dict:
    with _lock:
        users = _load_users()
        u = users.get(steam_id)
        if u is None:
            n = max([int(x["userId"]) for x in users.values()] + [0]) + 1
            u = {
                "steamId": steam_id,
                "userId": str(n),
                "name": "",
                "personalCode": "%08d" % n,
                "registered": False,
                "snsSteam": False,
                "gender": 0,
                "countryCode": "",
                "created": now(),
                "token": hashlib.sha256(
                    ("volzerk-mock" + steam_id).encode()
                ).hexdigest()[:32],
            }
            users[steam_id] = u
            _save_users(users)
        return dict(u)


def update_user(steam_id: str, **kw) -> dict:
    with _lock:
        users = _load_users()
        users[steam_id].update(kw)
        _save_users(users)
        return dict(users[steam_id])


def user_by_token(tok: str) -> dict | None:
    for u in _load_users().values():
        if u["token"] == tok:
            return u
    return None


def user_by_quest_token(tok: str | None) -> dict | None:
    if not tok:
        return None
    for u in _load_users().values():
        if u.get("questToken") == tok:
            return u
    return None


def issue_quest_token(steam_id: str) -> dict:
    """Return the user, creating a persistent random quest token if it has none."""
    with _lock:
        users = _load_users()
        u = users[steam_id]
        if "questToken" not in u:
            u["questToken"] = secrets.token_hex(32)
            _save_users(users)
        return dict(u)


# ── Thread-local acting user ──────────────────────────────────────────────────
def set_current_user(user: dict | None) -> None:
    _cur.user = user


def set_request_context(
    verified_user: dict | None = None,
    quest_token: str | None = None,
    idempotency_key: str | None = None,
    request_hash: str | None = None,
) -> None:
    """Per-request auth/idempotency state (reset at the start of every request)."""
    _cur.verified_user = verified_user
    _cur.quest_token = quest_token
    _cur.idempotency_key = idempotency_key
    _cur.request_hash = request_hash


def set_verified_user(user: dict | None) -> None:
    """Refresh the verified user of the current request (e.g. after a state change)."""
    _cur.verified_user = user


def verified_user() -> dict | None:
    """User authenticated via a quest token (None for unverified/legacy requests)."""
    return getattr(_cur, "verified_user", None)


def quest_token() -> str | None:
    return getattr(_cur, "quest_token", None)


def idempotency_key() -> str | None:
    return getattr(_cur, "idempotency_key", None)


def request_hash() -> str | None:
    return getattr(_cur, "request_hash", None)


def cur() -> dict:
    """Return the thread-local user or a safe default."""
    return (
        getattr(_cur, "user", None)
        or {
            "steamId": "0",
            "userId": "1",
            "name": "Mock",
            "personalCode": "00000001",
            "registered": True,
            "snsSteam": True,
        }
    )


def uid() -> str:
    return cur()["userId"]


def uname() -> str:
    return cur()["name"] or "Player%s" % cur()["userId"]
