"""Authentication helpers: Steam ticket parsing & token-based lookup."""
import struct
from typing import NamedTuple

from .quests import quest_manager
from .users import (
    get_or_create_user,
    issue_quest_token,
    user_by_quest_token,
    user_by_token,
    _load_users,
)


class AuthResult(NamedTuple):
    user: dict | None            # acting user (may be a legacy/fallback user)
    verified_user: dict | None   # set only when authenticated via quest token
    quest_token: str | None


def steam_id_from_ticket(ticket: str) -> str | None:
    """
    Steam-Auth-Session-Ticket layout:
      4 B  GCToken-Länge
      8 B  Token
      8 B  SteamID64 (little-endian)
      4 B  Zeit
    """
    try:
        sid = struct.unpack_from("<Q", bytes.fromhex(ticket), 12)[0]
        if sid >> 56 == 1:
            return str(sid)
    except Exception:
        pass
    return None


def resolve_auth(
    ticket: str | None,
    authorization: str | None,
    user_token: str | None,
) -> AuthResult:
    """
    Determine the acting user for the current request.
    Resolution order:
      1. Steam ticket  →  get-or-create (+ quest token when quest files define clearable quests)
      2. Authorization: Bearer <quest token>  →  verified user
      3. User-Token header  →  token lookup
      4. Fallback: last registered user (or None)
    """
    user = verified = token = None

    # 1 – Steam ticket
    if ticket:
        sid = steam_id_from_ticket(ticket)
        if sid:
            user = get_or_create_user(sid)
            if quest_manager.tracking_enabled:
                user = issue_quest_token(sid)
                verified = user
                token = user["questToken"]

    if user is None:
        # 2 – Bearer quest token
        bearer = (
            authorization[7:]
            if authorization and authorization.startswith("Bearer ")
            else None
        )
        verified = user_by_quest_token(bearer)
        token = bearer if verified else None
        # 3 – User-Token header
        user = verified or user_by_token(user_token)

    # 4 – last known user
    if user is None:
        known = list(_load_users().values())
        user = known[-1] if known else None

    return AuthResult(user, verified, token)


def resolve_user(ticket: str | None, user_token: str | None) -> dict | None:
    """Backwards-compatible wrapper: only the acting user, no quest-token auth."""
    return resolve_auth(ticket, None, user_token).user
