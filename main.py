from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def resume_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

@app.post("/submit", response_class=HTMLResponse)
def submit_form(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    skills: str = Form(...)
):
    return templates.TemplateResponse(
        "form.html",
        {
            "request": request,
            "name": name,
            "email": email,
            "skills": skills
        }
    )
