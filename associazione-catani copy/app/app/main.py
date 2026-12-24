# app/main.py
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
import flet.fastapi as flet_fastapi

from app.config import settings
from app.db.session import engine, Base
from app.api import auth, invii, moderazione, articoli, tutorial
from app.ui.app import main as flet_main


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await flet_fastapi.app_manager.start()
    yield
    await flet_fastapi.app_manager.shutdown()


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


@app.get("/health")
async def health():
    return {"ok": True}


# Monta Flet alla root: /api/... e /docs restano intatti
app.mount("/", flet_fastapi.app(flet_main))