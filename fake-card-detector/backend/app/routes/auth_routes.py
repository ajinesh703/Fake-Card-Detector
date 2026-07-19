from fastapi import APIRouter, HTTPException, Depends, status

from app.schemas.user_schema import RegisterRequest, LoginRequest, TokenResponse, UserOut
from app.database import users_collection
from app.models.user import UserModel
from app.auth.hashing import hash_password, verify_password
from app.auth.jwt_handler import create_access_token
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterRequest):
    existing = await users_collection.find_one({"email": payload.email})
    if existing:
        raise HTTPException(status_code=400, detail="an account with this email already exists")

    user = UserModel(
        name=payload.name,
        email=payload.email,
        hashed_password=hash_password(payload.password),
    )
    result = await users_collection.insert_one(user.to_doc())

    token = create_access_token(str(result.inserted_id), payload.email)
    return TokenResponse(access_token=token)


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest):
    doc = await users_collection.find_one({"email": payload.email})
    if not doc or not verify_password(payload.password, doc["hashed_password"]):
        raise HTTPException(status_code=401, detail="invalid email or password")

    token = create_access_token(str(doc["_id"]), doc["email"])
    return TokenResponse(access_token=token)


@router.get("/me", response_model=UserOut)
async def me(current_user: UserModel = Depends(get_current_user)):
    return UserOut(id=str(current_user.id), name=current_user.name, email=current_user.email)
