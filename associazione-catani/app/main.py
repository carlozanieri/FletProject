# app/main.py
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from app.config import settings
from app.db.session import engine, Base
from app.api import auth, invii, moderazione, articoli, tutorial


@asynccontextmanager
async def lifespan(app: FastAPI):
    # In sviluppo: crea le tabelle. In produzione usarai Alembic.
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

# Sessione server-side con cookie HttpOnly (nessuna credenziale in chiaro sul client)
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.secret_key,
    session_cookie="catani_session",
    same_site="lax",
    https_only=False,   # mettere True in produzione (HTTPS)
)

app.include_router(auth.router)
app.include_router(invii.router)
app.include_router(moderazione.router)
app.include_router(articoli.router)
app.include_router(tutorial.router)


@app.get("/health")
async def health():
    return {"ok": True}