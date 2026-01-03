from fastapi import FastAPI
from app.api.v1.users.routes import router as v1_users

app = FastAPI(title="Strategy1 – Version Centric")
app.include_router(v1_users, prefix="/api/v1")