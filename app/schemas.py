from pydantic import BaseModel
from datetime import datetime

class AlumnoBase(BaseModel):
    nombre: str
    apellido_paterno: str
    apellido_materno: str
    matricula: str
    correo: str

class AlumnoCreate(AlumnoBase):
    pass

class AlumnoResponse(AlumnoBase):
    id: int
    fecha_alta: datetime

    class Config:
        from_attributes = True


class LoginSchema(BaseModel):
    usuario: str
    password: str