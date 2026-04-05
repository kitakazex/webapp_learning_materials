from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.exc import SQLAlchemyError

from database import Base, SessionLocal, engine
from models import Memo

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def index(request: Request):
    db = SessionLocal()
    memos = db.query(Memo).order_by(Memo.id.desc()).all()
    db.close()
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "memos": memos,
            "error_message": ""
        }
    )


@app.post("/create")
def create_memo(request: Request, title: str = Form(...), content: str = Form(...)):
    title = title.strip()
    content = content.strip()

    db = SessionLocal()

    if title == "" or content == "":
        memos = db.query(Memo).order_by(Memo.id.desc()).all()
        db.close()
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "memos": memos,
                "error_message": "タイトルと内容を入力してください。"
            }
        )

    try:
        memo = Memo(title=title, content=content)
        db.add(memo)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        memos = db.query(Memo).order_by(Memo.id.desc()).all()
        db.close()
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "memos": memos,
                "error_message": "保存中にエラーが発生しました。"
            }
        )

    db.close()
    return RedirectResponse(url="/", status_code=303)


@app.get("/edit/{memo_id}")
def edit_page(request: Request, memo_id: int):
    db = SessionLocal()
    memo = db.query(Memo).filter(Memo.id == memo_id).first()
    db.close()

    if memo is None:
        return RedirectResponse(url="/", status_code=303)

    return templates.TemplateResponse(
        "edit.html",
        {
            "request": request,
            "memo": memo,
            "error_message": ""
        }
    )


@app.post("/update/{memo_id}")
def update_memo(request: Request, memo_id: int, title: str = Form(...), content: str = Form(...)):
    title = title.strip()
    content = content.strip()

    db = SessionLocal()
    memo = db.query(Memo).filter(Memo.id == memo_id).first()

    if memo is None:
        db.close()
        return RedirectResponse(url="/", status_code=303)

    if title == "" or content == "":
        db.close()
        return templates.TemplateResponse(
            "edit.html",
            {
                "request": request,
                "memo": memo,
                "error_message": "タイトルと内容を入力してください。"
            }
        )

    try:
        memo.title = title
        memo.content = content
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        db.close()
        return templates.TemplateResponse(
            "edit.html",
            {
                "request": request,
                "memo": memo,
                "error_message": "更新中にエラーが発生しました。"
            }
        )

    db.close()
    return RedirectResponse(url="/", status_code=303)


@app.post("/delete/{memo_id}")
def delete_memo(memo_id: int):
    db = SessionLocal()
    memo = db.query(Memo).filter(Memo.id == memo_id).first()

    if memo is not None:
        try:
            db.delete(memo)
            db.commit()
        except SQLAlchemyError:
            db.rollback()

    db.close()
    return RedirectResponse(url="/", status_code=303)
