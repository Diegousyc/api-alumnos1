from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./alumnos.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

import os

print("📂 DB PATH:", os.path.abspath("alumnos.db"))
import os

print("📂 DB REAL:", os.path.abspath("alumnos.db"))