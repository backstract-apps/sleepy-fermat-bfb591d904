

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-163bd330ce6d4b87a3a857fa06f8e99c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1NzQzMjAsInAiOnsicm9hIjp7Im5zIjpbImJmNTc2NzMyLTE4M2YtNDJiYi1hNmYzLTU1MzQwNTI3ZjgxYiJdfSwicnciOnsibnMiOlsiYmY1NzY3MzItMTgzZi00MmJiLWE2ZjMtNTUzNDA1MjdmODFiIl19fSwicmlkIjoiNGMzODI4NTgtYTZmZS00NDIwLTg1YzUtMTQ3Nzc5ZDA2OTZkIn0.6sqX44lQFvR2ELBbglNoiGIJQ80PBt_aCCYSE3OnMYHvhMF0CjmGBNMkX4l7tUKa_Bebud9-p_ZtO1kiBVBkAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

