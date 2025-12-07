from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from routes.blogs import blogs_router
from routes.users import users_router
from routes.authentication import auth_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ['http://localhost:3000'],
    allow_credentials = True,
    allow_methods = ['*'],
    allow_headers = ['*']
)

app.include_router(auth_router, tags=["Authentication"], prefix="/login")
app.include_router(users_router, tags=["Users"], prefix="/users")
app.include_router(blogs_router, tags=["Blogs"], prefix="/blogs")

# path operation decorator
@app.get("/")
# path operation function
def start_page():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/about")
def about_page():
    return {"message": "This is a sample FastAPI application with MongoDB integration."}

@app.get("/blogs-test")
def blog_page1(limit:int, published:bool = False, sort: Optional[str] = None):
    if published:
        return {"message": f'{limit} List of published blogs'}
    else:
        return {"message": f'{limit} List of unpublished blogs'}

@app.get("/blog-test/{id}")
def blog_page2(id: int):
    return {"ID of blog in integers": id}


# if __name__ == "__main__":
#     uvicorn.run(app,host="127.0.0.1",port=9000) #python3 main.py


