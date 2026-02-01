import time
from fastapi import HTTPException, Request
from collections import defaultdict

_requests = defaultdict(list)

def rate_limiter(request: Request, limit: int, window: int):
    ip = request.client.host
    now = time.time()

    _requests[ip] = [t for t in _requests[ip] if now - t < window]

    if len(_requests[ip]) >= limit:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    _requests[ip].append(now)

#fixed window, in-memory, IP-based rate limiter.