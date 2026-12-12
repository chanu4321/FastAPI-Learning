# server to server talk after valid secret key

from fastapi import Header, HTTPException

# in prod to be in .env
API_KEY = "mysecretkey"

def verify_api_key(x_api_key: str = Header()):
    """Verify the API key provided in the request header."""
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key