
from bson import ObjectId
from schemas.users import userEntityForBlog
from config.db import users_collection


async def blogEntity(item) -> dict:
    user = await users_collection.find_one({"_id": ObjectId(item["user_id"])})
    userDict = userEntityForBlog(user) if user else None
    return  {
        "id": str(item["_id"]),
        "title": item["title"],
        "body": item["body"],
        "published": item["published"],
        "user": userDict
    }

async def blogEntities(items) -> list:
    return [await blogEntity(item) for item in items]