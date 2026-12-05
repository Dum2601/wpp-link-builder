from fastapi import FastAPI, Form
from fastapi.staticfiles import StaticFiles

from src.model.text_std import format_text

app = FastAPI()


@app.post("/generate")
def generate_link(
    num: str = Form(...),
    text: str = Form("")
):
    formatted_text = format_text(text)

    link = f"https://wa.me/{num}?text={formatted_text}"

    return {"link": link}


app.mount(
    "/",
    StaticFiles(directory="src/view", html=True),
    name="view"
)