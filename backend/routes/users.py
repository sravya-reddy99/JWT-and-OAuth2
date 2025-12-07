from bson import ObjectId
from fastapi import APIRouter, HTTPException 
from models.user import User, Show_User
from config.db import users_collection
from schemas.users import userEntity, userEntities
from hashing import Hashing
from schemas.users_aggregation import get_all_users_with_blogs, get_user_with_blogs

users_router = APIRouter()


@users_router.post("/", status_code=201, response_model=Show_User)
async def create_user(user: User):
    user.password = Hashing().hashed_password(user.password)
    inserted_user = await users_collection.insert_one(dict(user))
    new_user = await users_collection.find_one({"_id": inserted_user.inserted_id})
    return await userEntity(new_user)

@users_router.get("/aggregation/{id}", response_model=Show_User)
async def get_user_aggregation(id: str):
    user = await get_user_with_blogs(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    for blog in user["blogs"]:
        blog["id"] = str(blog["_id"])
        del blog["_id"]
    user["id"] = str(user["_id"])
    del user["_id"]
    return user

@users_router.get("/aggregation", response_model=list[Show_User])
async def get_all_users_aggregation():
    users = await get_all_users_with_blogs()
    for user in users:
        for blog in user["blogs"]:
            blog["id"] = str(blog["_id"])
            del blog["_id"]
        user["id"] = str(user["_id"])
        del user["_id"]
    return users

@users_router.get("/{id}", response_model=Show_User)
async def get_user(id: str):
    user = await users_collection.find_one({"_id": ObjectId(id)})
    if user:
        return await userEntity(user)
    raise HTTPException(status_code=404, detail="User not found") 

@users_router.get("/", response_model=list[Show_User])
async def get_all_users():
    users = await users_collection.find().to_list(None)
    return await userEntities(users)