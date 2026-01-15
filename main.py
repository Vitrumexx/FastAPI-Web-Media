from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()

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

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return f"<h1>{posts[0]['title']}</h1>"

@app.get("/api/posts")
def get_post():
    return posts