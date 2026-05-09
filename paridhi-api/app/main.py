from fastapi import FastAPI
from dotenv import load_dotenv
from app.database import engine, Base
from app.routers import auth, users, admin

load_dotenv()

app = FastAPI(title="Paridhi 2026 API")

Base.metadata.create_all(bind=engine)   # creates tables on startup

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(admin.router)