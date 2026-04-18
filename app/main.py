from fastapi import FastAPI
from app.database import Base, engine
from app.routes import students, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Alumnos",
    description="Examen Backend con FastAPI",
    version="1.0"
)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(students.router, prefix="/students", tags=["Students"])
