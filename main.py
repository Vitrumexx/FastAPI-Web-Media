from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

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
]

@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html",
                                      {"posts": posts,
                                       "title": "Home"})

@app.get("/api/posts")
def get_post():
    return posts