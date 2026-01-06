from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from database.collection import users_collections
from utils.handler import decode
from bson import ObjectId

bearer_schema = HTTPBearer()

async def get_current_user(credentials:HTTPAuthorizationCredentials = Depends(bearer_schema)):
    token = credentials.credentials
    try:
        payload = decode(token)
        user = await users_collections.find_one({"_id":ObjectId(payload["user_id"])})
        if not user:
            raise HTTPException(status_code=400,detail="User not found")
        return user
    except Exception:
        raise HTTPException(status_code=400,detail=str(Exception))
    
def admin_only (user = Depends(get_current_user)):
    if user.get("role") != "admin":
        raise HTTPException(status_code=400,detail="Admin acces only")
    return user
