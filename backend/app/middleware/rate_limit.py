"""Rate limiting using SlowAPI (in-memory or Redis)."""

from slowapi import Limiter
from slowapi.util import get_remote_address


def get_identifier(request):
    return get_remote_address(request) or "anonymous"


limiter = Limiter(key_func=get_identifier)
