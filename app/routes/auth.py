from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas
from app.auth import crear_token
from passlib.context import CryptContext

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔐 LOGIN
@router.post("/login")
def login(data: schemas.LoginSchema, db: Session = Depends(get_db)):
    user = db.query(models.Usuario).filter(
        models.Usuario.usuario == data.usuario
    ).first()

    if not user or not pwd_context.verify(data.password, user.password):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token = crear_token({"sub": user.usuario})

    return {"token": token}


# 📝 REGISTER
@router.post("/register")
def register(data: schemas.LoginSchema, db: Session = Depends(get_db)):
    try:
        print("📥 DATA:", data)

        user_exist = db.query(models.Usuario).filter(
            models.Usuario.usuario == data.usuario
        ).first()

        if user_exist:
            raise HTTPException(status_code=400, detail="El usuario ya existe")

        hashed_password = pwd_context.hash(data.password)

        nuevo_usuario = models.Usuario(
            usuario=data.usuario,
            password=hashed_password
        )

        db.add(nuevo_usuario)
        db.commit()

        print("✅ Usuario creado")

        return {"mensaje": "Usuario creado correctamente"}

    except Exception as e:
        print("🔥 ERROR REAL:", e)
        raise HTTPException(status_code=500, detail=str(e))