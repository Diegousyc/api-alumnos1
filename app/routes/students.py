from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import SessionLocal
from app import models, schemas
from app.dependencies import verificar_token

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 📋 PUBLICO
@router.get("/")
def obtener_alumnos(db: Session = Depends(get_db)):
    return db.query(models.Alumno).all()


@router.get("/{id}")
def obtener_alumno(id: int, db: Session = Depends(get_db)):
    alumno = db.query(models.Alumno).filter(models.Alumno.id == id).first()

    if not alumno:
        raise HTTPException(status_code=404, detail="No encontrado")

    return alumno


# 🔒 PROTEGIDOS
@router.post("/")
def crear_alumno(alumno: schemas.AlumnoCreate, db: Session = Depends(get_db), user=Depends(verificar_token)):
    nuevo = models.Alumno(**alumno.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


@router.put("/{id}")
def actualizar_alumno(id: int, datos: schemas.AlumnoCreate, db: Session = Depends(get_db), user=Depends(verificar_token)):
    alumno = db.query(models.Alumno).filter(models.Alumno.id == id).first()

    if not alumno:
        raise HTTPException(status_code=404, detail="No encontrado")

    for key, value in datos.dict().items():
        setattr(alumno, key, value)

    db.commit()
    db.refresh(alumno)

    return alumno


@router.delete("/{id}")
def eliminar_alumno(id: int, db: Session = Depends(get_db), user=Depends(verificar_token)):
    alumno = db.query(models.Alumno).filter(models.Alumno.id == id).first()

    if not alumno:
        raise HTTPException(status_code=404, detail="No encontrado")

    db.delete(alumno)
    db.commit()

    return {"mensaje": "Alumno eliminado"}


# 📅 FILTRO
@router.get("/filtro/")
def filtrar(fecha_inicio: str, fecha_fin: str, db: Session = Depends(get_db)):
    inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d")
    fin = datetime.strptime(fecha_fin, "%Y-%m-%d")

    return db.query(models.Alumno).filter(
        models.Alumno.fecha_alta >= inicio,
        models.Alumno.fecha_alta <= fin
    ).all()

