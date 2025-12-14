import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Cloud Run will inject this environment variable
DATABASE_URL = os.environ.get("DATABASE_URL")

# Configuration required for Supabase (sslmode)
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to obtain the DB in each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()