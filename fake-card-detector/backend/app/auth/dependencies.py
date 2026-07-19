from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from bson import ObjectId

from app.auth.jwt_handler import decode_access_token
from app.database import users_collection
from app.models.user import UserModel

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


async def get_current_user(token: str = Depends(oauth2_scheme)) -> UserModel:
    creds_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = decode_access_token(token)
    if payload is None:
        raise creds_error

    user_id = payload.get("sub")
    if not user_id:
        raise creds_error

    doc = await users_collection.find_one({"_id": ObjectId(user_id)})
    if doc is None:
        raise creds_error

    return UserModel.from_doc(doc)
