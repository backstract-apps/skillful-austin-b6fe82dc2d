

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0364a0a3ab8d4c8d8eda914cd2bfb16d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzIyNzU1ODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNhM2RiLTM5MDEtNzRjYS1iZmQzLTg4OTc2YjM2N2M2YiJdfSwicnciOnsibnMiOlsiMDE5Y2EzZGItMzkwMS03NGNhLWJmZDMtODg5NzZiMzY3YzZiIl19fSwicmlkIjoiYTk1OWIwNzYtMGMzYy00ZjYyLWJlNDAtOGJhZmFhNWQ0NmZlIn0.NYLGJBhC6rAXrkcUli49PrOp2fig6gFiVySTs9VvPjI2KI6sMeJcIKF_RmbQAt2t29CsjYQzT-3BDus8zOaOCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

