from fastapi import FastAPI
from app.api import user
from app.models import model
from app.database.database import engine

model.Base.metadata.create_all(bind=engine)

app = user.app

