# api/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from api.config import settings
from api.db.session import engine, Base
from api.routers import auth, invii, moderazione, articoli, tutorial
from fastapi.staticfiles import StaticFiles
from api.routers import auth, invii, moderazione, articoli, tutorial, admin
from api.routers import auth, invii, moderazione, articoli, tutorial, admin, vocimenu, analisi

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    SessionMiddleware,
    secret_key=settings.secret_key,
    session_cookie="catani_session",
    same_site="lax",
    https_only=False,
)

app.include_router(auth.router)
app.include_router(invii.router)
app.include_router(moderazione.router)
app.include_router(articoli.router)
app.include_router(tutorial.router)
app.include_router(admin.router)
app.include_router(vocimenu.router)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
app.include_router(analisi.router)
@app.get("/health")
async def health():
    return {"ok": True}