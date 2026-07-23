"""Thin Redis wrapper for caching search responses.

Design decision: the cache is an optimization, never a dependency. Every call
degrades gracefully — if Redis is down or not installed, reads return None and
writes are no-ops, so the API keeps serving (just without the cache hit).
"""

import json
import logging

from . import config

logger = logging.getLogger(__name__)

try:
    import redis  # type: ignore

    _client = redis.Redis.from_url(
        config.REDIS_URL, socket_connect_timeout=0.5, socket_timeout=0.5
    )
except Exception:  # pragma: no cover - import/connect config issues
    _client = None


def _enabled() -> bool:
    return config.CACHE_ENABLED and _client is not None


def get_json(key: str):
    if not _enabled():
        return None
    try:
        raw = _client.get(key)
        return json.loads(raw) if raw else None
    except Exception as exc:
        logger.debug("cache read skipped: %s", exc)
        return None


def set_json(key: str, value, ttl_seconds: int = config.SEARCH_CACHE_TTL_SECONDS) -> None:
    if not _enabled():
        return
    try:
        _client.setex(key, ttl_seconds, json.dumps(value))
    except Exception as exc:
        logger.debug("cache write skipped: %s", exc)
