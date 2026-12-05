
from fastapi import FastAPI, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from src.model.text_std import format_text

app = FastAPI()

templates = Jinja2Templates(directory="src/view")

app.mount(
    "/static",
    StaticFiles(directory="src/view"),
    name="static"
)


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"link": None}
    )


@app.post("/generate")
def generate(
    request: Request,
    num: str = Form(...),
    text: str = Form("")
):
    formatted_text = format_text(text)

    link = f"https://wa.me/{num}?text={formatted_text}"

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"link": link}
    )
