from datetime import datetime,timedelta
import jwt
from config import JWT_SECRET,JWT_EXP_SECONDS

def encode(payload: str):
    payload_copy = payload.copy()
    payload_copy["exp"] = datetime.utcnow() + timedelta(seconds=JWT_EXP_SECONDS)
    return jwt.encode(payload_copy,JWT_SECRET,algorithm="HS256")

def decode(token: str):
    try:
        payload = jwt.decode(token,JWT_SECRET,algorithms="HS256")
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token expire")
    except jwt.InvalidTokenError:
        raise Exception("Invalid Token")