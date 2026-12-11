"""Central configuration: paths, env-var flags, constants."""
import os

# ── Paths ──────────────────────────────────────────────────────────────────────
_HERE = os.path.dirname(os.path.abspath(__file__))
_SERVERFILES = os.path.dirname(_HERE)  # …/serverfiles
LOG_FILE = os.path.join(_SERVERFILES, "mock_requests.log")
USERS_FILE = os.path.join(_SERVERFILES, "users.json")
KEEP_FILE = os.path.join(_SERVERFILES, "keep.txt")
CERT_FILE = r".\cert.pem"
KEY_FILE = r".\key.pem"
SKEL_SRCDIR = r"C:\Users\philip.asx\.copilot\session-state\f9a4d511-0953-49d3-8496-bf546748c091\files\diff\DiffableCs\Database\Ammo"
SKEL_LOG = os.path.join(_SERVERFILES, "skel_cache.json")
STREAMING_DIR = os.path.join(
    _SERVERFILES, "volzerk", "volzerk_Data", "StreamingAssets", "streaming"
)
# Folder with the quest files (<questId>.json + default.json), see quests/data/README.md.
# Change it here or with MOCK_QUESTS_DIR; a relative path is relative to the serverfiles folder.
QUESTS_DIR = os.path.join(_HERE, "quests", "data")
if os.environ.get("MOCK_QUESTS_DIR"):
    QUESTS_DIR = os.path.join(_HERE, os.environ["MOCK_QUESTS_DIR"])   # absolute paths stay as given


# Language-specific videos that are served from a local fallback file instead
VIDEO_FALLBACKS = {
    "/assets/streaming/477e9cb5ce3b8ba9449b7897a21ba6b9.mp4": "4aa8ff3bce81486ce1a4ef31e7dd7754.mp4",
    "/assets/streaming/558391c74428d45fe388dfb018e6ce6c.mp4": "982d889cff3d9022b9c76af78bd17fb0.mp4",
}

# ── Env-var switches ───────────────────────────────────────────────────────────
SKIP_PROLOGUE: bool = os.environ.get("MOCK_SKIP_PROLOGUE", "0") == "1"
# The quest the account is "in" (-1 = none). Everything else about quests lives in QUESTS_DIR.
MOCK_CUR_QUEST: int = int(os.environ.get("MOCK_CUR_QUEST", "900001109"))
MOCK_CHARACTER_ID: int = int(os.environ.get("MOCK_CHARACTER_ID", "1001"))
MOCK_VIDEO_LANGUAGE_FALLBACK: bool = os.environ.get("MOCK_VIDEO_LANGUAGE_FALLBACK") == "1"

# ── Server ─────────────────────────────────────────────────────────────────────
HOST = "127.0.0.1"
PORT = 8092
