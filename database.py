import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Cloud Run will inject this environment variable
DATABASE_URL_RAW = os.environ.get("DATABASE_URL")

# Verify the URL before creating the engine
if not DATABASE_URL_RAW:
    raise ValueError("FATAL ERROR: DATABASE_URL environment variable is missing!")

# 3. Adapt the URL for SQLAlchemy/psycopg2 if necessary
# This replaces the initial 'postgresql://' with 'postgresql+psycopg2://'
if DATABASE_URL_RAW.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL_RAW.replace("postgres://", "postgresql+psycopg2://", 1)
elif DATABASE_URL_RAW.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL_RAW.replace("postgresql://", "postgresql+psycopg2://", 1)
else:
    DATABASE_URL = DATABASE_URL_RAW

# Configuration required for Supabase (sslmode)
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True #This improves performance in FastAPI
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to obtain the DB in each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()