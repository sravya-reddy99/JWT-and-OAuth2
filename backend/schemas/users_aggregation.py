from bson import ObjectId
from config.db import users_collection

async def get_user_with_blogs(user_id:str):
    pipeline = [
        {
            "$match": {
                "_id": ObjectId(user_id)
            }
        },
        {
            "$addFields": {
                "user_id_str": { "$toString": "$_id" }
            }
        },
        {
            "$lookup": {
                "from": "blogs",
                "localField": "user_id_str",
                "foreignField": "user_id",
                "as": "blogs"
            }
        },
        {
            "$project" : {
                "_id": 1,
                "name": 1,
                "email": 1,
                "role": 1,
                "blogs._id": 1,
                "blogs.title": 1,
                "blogs.body": 1,
                "blogs.published": 1
            }
        }
    ]

    result = await users_collection.aggregate(pipeline).to_list(1)
    return result[0] if result else None

async def get_all_users_with_blogs():
    pipeline = [
        {
            "$addFields": {
                "user_id_str": { "$toString": "$_id" }
            }
        },
        {
            "$lookup": {
                "from": "blogs",
                "localField": "user_id_str",
                "foreignField": "user_id",
                "as": "blogs"
            }
        },
        {
            "$project" : {
                "_id": 1,
                "name": 1,
                "email": 1,
                "role": 1,
                "blogs._id": 1,
                "blogs.title": 1,
                "blogs.body": 1,
                "blogs.published": 1
            }
        }
    ]

    results = await users_collection.aggregate(pipeline).to_list(None)
    return results
    