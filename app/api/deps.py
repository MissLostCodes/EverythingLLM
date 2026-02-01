from fastapi import Header, Request, Depends, HTTPException
from app.core.rate_limit import rate_limiter
from app.core.config import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW

def get_api_key(x_api_key: str = Header(...)):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="API key missing")
    return x_api_key

def common_deps(request: Request):
    rate_limiter(request, RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW)

