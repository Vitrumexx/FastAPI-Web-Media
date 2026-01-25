from logging import exception

from fastapi import FastAPI, Request, HTTPException, status
from fastapi.openapi.utils import status_code_ranges
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

posts: list[dict] = [
    {
        "id": 1,
        "author": "John Warhammer",
        "title": "I like Warhammer",
        "content": "Have you ever played Warhammer? It's great, I can't believe someone imagined universe like that",
        "date_posted": "January 15, 2026",
    },
    {
        "id": 2,
        "author": "Lucas Heinz",
        "title": "I just learned FastAPI!",
        "content": "FastAPI is a great framework that is easy to work with!",
        "date_posted": "December 21, 2025",
    },
{
        "id": 3,
        "author": "Mercury Mason",
        "title": "What happened with gamedev?",
        "content": "Did y'all noticed that modern video games are so bad, that community and modders have to fix it and create their own story to play normally?",
        "date_posted": "December 15, 2025",
    },
    {
        "id": 4,
        "author": "Karen Spark",
        "title": "I'm done",
        "content": "Last time I visited fancy restraunt, they've put a cockroach in my salad!!! And they started to say that it is an onion! Do they think that I'm dump or smth?!?!?!?!",
        "date_posted": "November 30, 2025",
    },
]

@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html",
                                      {"posts": posts,
                                       "title": "Home"})

@app.get("/api/posts")
def get_posts():
    return posts

@app.get("/posts/{post_id}", include_in_schema=False)
def post_page(request: Request, post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            title = post["title"][:50]
            return templates.TemplateResponse(request, "post.html",
                                                      {"post": post,
                                                       "title": title})
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")

@app.get("/api/posts/{post_id}")
def get_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")

@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please, check your request."
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "title": exception.status_code,
            "message": message,
        },
        status_code=exception.status_code,
    )