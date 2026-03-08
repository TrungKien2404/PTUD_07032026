# from fastapi import FastAPI, Request, Form, Depends
# from fastapi.responses import RedirectResponse
# from fastapi.templating import Jinja2Templates
# from sqlalchemy.orm import Session

# import models
# from database import engine, SessionLocal

# app = FastAPI()

# models.Base.metadata.create_all(bind=engine)

# templates = Jinja2Templates(directory="templates")


# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# @app.get("/")
# def list_students(request: Request, db: Session = Depends(get_db)):
#     students = db.query(models.Student).all()
#     return templates.TemplateResponse(
#         "index.html",
#         {"request": request, "students": students}
#     )


# @app.get("/add")
# def add_page(request: Request):
#     return templates.TemplateResponse(
#         "add_student.html",
#         {"request": request}
#     )


# @app.post("/add")
# def add_student(
#     student_id: str = Form(...),
#     name: str = Form(...),
#     birth_year: int = Form(...),
#     major: str = Form(...),
#     gpa: float = Form(...),
#     db: Session = Depends(get_db)
# ):
#     student = models.Student(
#         student_id=student_id,
#         name=name,
#         birth_year=birth_year,
#         major=major,
#         gpa=gpa
#     )

#     db.add(student)
#     db.commit()

#     return RedirectResponse("/", status_code=303)


# @app.get("/edit/{student_id}")
# def edit_page(student_id: str, request: Request, db: Session = Depends(get_db)):
#     student = db.query(models.Student).filter(
#         models.Student.student_id == student_id
#     ).first()

#     return templates.TemplateResponse(
#         "edit_student.html",
#         {"request": request, "student": student}
#     )


# @app.post("/edit/{student_id}")
# def edit_student(
#     student_id: str,
#     name: str = Form(...),
#     birth_year: int = Form(...),
#     major: str = Form(...),
#     gpa: float = Form(...),
#     db: Session = Depends(get_db)
# ):
#     student = db.query(models.Student).filter(
#         models.Student.student_id == student_id
#     ).first()

#     student.name = name
#     student.birth_year = birth_year
#     student.major = major
#     student.gpa = gpa

#     db.commit()

#     return RedirectResponse("/", status_code=303)


# @app.get("/delete/{student_id}")
# def delete_student(student_id: str, db: Session = Depends(get_db)):
#     student = db.query(models.Student).filter(
#         models.Student.student_id == student_id
#     ).first()

#     if student:
#         db.delete(student)
#         db.commit()

#     return RedirectResponse("/", status_code=303)
from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi.staticfiles import StaticFiles
import csv
import io

import models
from database import engine, SessionLocal

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
models.Base.metadata.create_all(bind=engine)

templates = Jinja2Templates(directory="templates")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def list_students(request: Request, search: str = "", db: Session = Depends(get_db)):

    if search:
        students = db.query(models.Student).filter(
            models.Student.name.contains(search)
        ).all()
    else:
        students = db.query(models.Student).all()

    total = db.query(func.count(models.Student.student_id)).scalar()
    avg_gpa = db.query(func.avg(models.Student.gpa)).scalar()

    major_stats = db.query(
        models.Student.major,
        func.count(models.Student.student_id)
    ).group_by(models.Student.major).all()

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "students": students,
            "total": total,
            "avg_gpa": avg_gpa,
            "major_stats": major_stats
        }
    )


@app.get("/add")
def add_page(request: Request):
    return templates.TemplateResponse("add_student.html", {"request": request})


@app.post("/add")
def add_student(
    student_id: str = Form(...),
    name: str = Form(...),
    birth_year: int = Form(...),
    major: str = Form(...),
    gpa: float = Form(...),
    class_id: str = Form(...),
    db: Session = Depends(get_db)
):

    student = models.Student(
        student_id=student_id,
        name=name,
        birth_year=birth_year,
        major=major,
        gpa=gpa,
        class_id=class_id
    )

    db.add(student)
    db.commit()

    return RedirectResponse("/", status_code=303)


@app.get("/delete/{student_id}")
def delete_student(student_id: str, db: Session = Depends(get_db)):

    student = db.query(models.Student).filter(
        models.Student.student_id == student_id
    ).first()

    if student:
        db.delete(student)
        db.commit()

    return RedirectResponse("/", status_code=303)


@app.get("/export")
def export_csv(db: Session = Depends(get_db)):

    students = db.query(models.Student).all()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["ID", "Name", "Birth Year", "Major", "GPA", "Class"])

    for s in students:
        writer.writerow([
            s.student_id,
            s.name,
            s.birth_year,
            s.major,
            s.gpa,
            s.class_id
        ])

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=students.csv"}
    )