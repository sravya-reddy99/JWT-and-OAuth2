from typing import Annotated
from fastapi import APIRouter, HTTPException,status,Depends
from fastapi.security import OAuth2PasswordRequestForm
from models.login import LoginModel
from config.db import users_collection
from hashing import Hashing
from jwt_token import create_access_token
from models.token import Token

auth_router = APIRouter()

@auth_router.post("/", response_model=Token)
async def login(request: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = await users_collection.find_one({"email": request.username})
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "User Not Found. Please Register!!")
    if not Hashing().verify_password(request.password, user["password"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "Incorrect Password")
    
    access_token = create_access_token(
        data={"sub": user["email"]}
    )
    return Token(access_token=access_token, token_type="bearer")



# @auth_router.post("/", response_model=Token)
async def loginJWT(loginModel: LoginModel):
    user = await users_collection.find_one({"email": LoginModel.username})
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "User Not Found. Please Register!!")
    if not Hashing().verify_password(LoginModel.password, user["password"]):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "Incorrect Password")
    
    access_token = create_access_token(
        data={"sub": user["email"]}
    )
    return Token(access_token=access_token, token_type="bearer")
    
