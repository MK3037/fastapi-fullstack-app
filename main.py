from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime

app = FastAPI()

# Mount the static directory for CSS, JS, images, etc.
app.mount("/static", StaticFiles(directory="static"), name="static")

# Set up Jinja2 templates
templates = Jinja2Templates(directory="templates")

# Mock posts structured with nested author objects to match home.html
posts: list[dict] = [
    {
        "id": 1,
        "author": {
            "id": 1,
            "username": "Corey Schafer",
            "image_path": "/static/profile_pics/default.jpg"
        },
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": datetime(2025, 4, 20),
    },
    {
        "id": 2,
        "author": {
            "id": 2,
            "username": "Jane Doe",
            "image_path": "/static/profile_pics/default.jpg"
        },
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": datetime(2025, 4, 21),
    },
]

@app.get("/", include_in_schema=False, name='home')
@app.get("/posts", include_in_schema=False, name='posts')
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title": "Home"})

@app.get("/api/posts")
def get_posts():
    return posts

@app.get("/api/posts/{post_id}")
def get_post(request:Request, post_id: int):
    for post in posts:
        if post.get("id")==post_id:
            return templates.TemplateResponse(request, "post.html", {"post": post, "title": "posts"})
    return {"error"}

from fastapi.responses import HTMLResponse

# Placeholder routes so url_for() in layout.html resolves (real pages come later)
@app.get("/account", include_in_schema=False)
def account_page():
    return HTMLResponse("<h1>Account page coming soon</h1>")

@app.get("/login", include_in_schema=False)
def login_page():
    return HTMLResponse("<h1>Login page coming soon</h1>")

@app.get("/register", include_in_schema=False)
def register_page():
    return HTMLResponse("<h1>Register page coming soon</h1>")


@app.get("/mihir")
def mihir():
    return HTMLResponse("mihir")