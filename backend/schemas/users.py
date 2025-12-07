from config.db import blogs_collection

def userEntityForBlog(item) -> dict:
    return {
        "id": str(item["_id"]),
        "name": item["name"],
        "email": item["email"],
        "role": item["role"]
    }

async def userEntity(item) -> dict:
    blogs = await blogs_collection.find({"user_id": str(item["_id"])}).to_list(None)
    return {
        "id": str(item["_id"]),
        "name": item["name"],
        "email": item["email"],
        "role": item["role"],
        "blogs": [{
            "id": str(blog["_id"]),
            "title": blog["title"],
            "body": blog["body"],
            "published": blog["published"]
        } for blog in blogs]
    }

async def userEntities(items) -> list:
    return [await userEntity(item) for item in items]