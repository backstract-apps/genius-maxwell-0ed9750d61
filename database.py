

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-79025cc1b83141148c9a35d89ac91f63-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg4MDA4NTcsInAiOnsicm9hIjp7Im5zIjpbIjc2OGQ1MmQ5LTczZTAtNDQxOS1hMDllLTdjZTQ4Y2Y2NDNkYSJdfSwicnciOnsibnMiOlsiNzY4ZDUyZDktNzNlMC00NDE5LWEwOWUtN2NlNDhjZjY0M2RhIl19fSwicmlkIjoiMjQyMjY5NDAtZjg4MS00YjBkLWE3MDUtMjQ4NGYwMjFhY2UzIn0.dPuc3QZQJ-mqX9hb9G-en0WOS74cwkcMHQNVV_MhrEJ-IJFysY51mdjj21fqmUhSA77QOiEz9HcPoQfqhDoCAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

