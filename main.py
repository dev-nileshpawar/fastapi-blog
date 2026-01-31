from fastapi import FastAPI, Request, HTTPException, status
from fastapi.responses import HTMLResponse
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletHTTPException

posts : list[dict] = [{
    "id": 1,
    "author": "Nilesh",
    "title": "Why FastAPI Is Replacing Flask",
    "content": "FastAPI offers built-in validation, async support, and automatic API docs, making it ideal for modern backend systems.",
    "date_posted": "2026-01-31"
  }, {
    "id": 2,
    "author": "Aarav Sharma",
    "title": "Scaling Node.js with AWS Lambda",
    "content": "Serverless architecture allows applications to scale automatically while reducing operational overhead.",
    "date_posted": "2026-01-30"
  }]


app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse, include_in_schema= False, name="home")
@app.get("/posts", response_class=HTMLResponse, name="posts")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts":posts, "title":"Home"})

@app.get("/api/posts")
def get_posts():
    return posts

@app.get("/api/posts/{post_id}", name="post")
def get_post(post_id: int):
    post = list(filter(lambda x: x["id"]==post_id, posts))
    if len(post)>0:
        return post
    else:
        return HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="Post not found")


@app.get("/login")
def login(request: Request):
    return templates.TemplateResponse(request, "login.html", )