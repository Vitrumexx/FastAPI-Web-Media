from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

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
def get_post():
    return posts