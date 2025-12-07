from bson import ObjectId
from fastapi import APIRouter, HTTPException, status, Response, Depends
from models.blogs import Blog, Show_Blog
from models.user import User
from config.db import blogs_collection, users_collection
from schemas.blogs import blogEntity, blogEntities
from typing import List
from oauth2 import get_current_user

blogs_router = APIRouter()

@blogs_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Show_Blog)
async def create_blog(blog: Blog, current_user: User = Depends(get_current_user)):
    user = await users_collection.find_one({"_id": ObjectId(blog.user_id)})
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    inserted_blog = await blogs_collection.insert_one(dict(blog))
    new_blog = await blogs_collection.find_one({"_id": inserted_blog.inserted_id})
    return await blogEntity(new_blog)

@blogs_router.get("/", status_code=status.HTTP_200_OK, response_model=List[Show_Blog])
async def get_all_blogs(current_user: User = Depends(get_current_user)) -> List[Show_Blog]:
    blogs = await blogs_collection.find().to_list(None)
    print(blogs)
    return await blogEntities(blogs)
    
@blogs_router.get("/{id}", status_code=status.HTTP_200_OK, response_model=Show_Blog)
async def get_blog(id: str, current_user: User = Depends(get_current_user)):
    blog = await blogs_collection.find_one({"_id": ObjectId(id)})
    if blog:
        return await blogEntity(blog)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")

@blogs_router.put("/{id}", status_code=status.HTTP_200_OK, response_model=Show_Blog)
async def update_blog(id: str, blog: Blog, response: Response, current_user: User = Depends(get_current_user)):
    result = await blogs_collection.update_one({"_id": ObjectId(id)}, {"$set": dict(blog)})
    if result.modified_count:
        updated_blog = await blogs_collection.find_one({"_id": ObjectId(id)})
        return await blogEntity(updated_blog)
    response.status_code = status.HTTP_404_NOT_FOUND
    return {"message": "Blog not found"}
    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")

@blogs_router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_blog(id: str, current_user: User = Depends(get_current_user)):
    result = await blogs_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count:
        return 
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")