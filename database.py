

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-47a858b6570b45a28cb73893e4beafff-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjgyODkyMDgsInAiOnsicm9hIjp7Im5zIjpbIjE4OGU5ZjcxLTk4NzQtNDZmMi1hZjc4LWJiMzkzOGEyMTRiMyJdfSwicnciOnsibnMiOlsiMTg4ZTlmNzEtOTg3NC00NmYyLWFmNzgtYmIzOTM4YTIxNGIzIl19fSwicmlkIjoiYTFlZGFjZjktMGJiNC00OThjLTgxM2EtZWFhZDg0NmU2ZWQ5In0.jO8QdV4X_D7y6xMCH-gxs3I3lASTnY93KPYRAtVdlyx5-cuJs6BlGi5VelK_CSWp1Z-XBBDLwcKyFi7dj1BqAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

