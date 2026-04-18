from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .database import Base

class Alumno(Base):
    __tablename__ = "alumnos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    apellido_paterno = Column(String, nullable=False)
    apellido_materno = Column(String, nullable=False)
    matricula = Column(String, unique=True)
    correo = Column(String, unique=True)
    fecha_alta = Column(DateTime, default=datetime.utcnow)


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    usuario = Column(String, unique=True)
    password = Column(String) 