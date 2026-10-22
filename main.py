from fastapi import FastAPI, Request, HTTPException, status
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from schemas import PostCreate, PostResponse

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
        "date_posted": "2025, 4, 20",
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
        "date_posted": "2025, 4, 21",
    },
]

@app.get("/", include_in_schema=False, name='home')
@app.get("/posts", include_in_schema=False, name='posts')
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title": "Home"})

@app.get("/posts/{post_id}", include_in_schema=False)
def post_page(request:Request, post_id: int):
    for post in posts:
        if post.get("id")==post_id:
            return templates.TemplateResponse(request, "post.html", {"post": post, "title": post.get("title")[:30]})
    # return templates.TemplateResponse(request, "error.html", {})
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


@app.get("/api/posts")
def get_posts():
    return posts

@app.get("api/posts/{post_id}")
def get_post(request:Request, post_id: int):
    for post in posts:
        if post.get("id")==post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")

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


@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please check your request and try again."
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

@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "message": "Invalid request. Please check your input and try again.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )