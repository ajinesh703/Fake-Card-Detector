from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import ping_db
from app.routes import auth_routes, scan_routes, history_routes

app = FastAPI(title="Card Forgery Check API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(scan_routes.router)
app.include_router(history_routes.router)


@app.get("/")
async def root():
    return {"status": "ok", "service": "card-forgery-check"}


@app.get("/health")
async def health():
    db_connected = await ping_db()
    return {"api": "up", "db_connected": db_connected}
