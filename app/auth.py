from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "clave_super_secreta"
ALGORITHM = "HS256"

def crear_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=2)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

