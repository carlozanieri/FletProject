# api/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.auth.security import verify_password
from api.auth.deps import get_db, get_current_user
from api.db.models import Utente

router = APIRouter(prefix="/api/auth", tags=["auth"])


class LoginIn(BaseModel):
    username: str
    password: str
    istituto_id: str
    classe_id: str


@router.post("/login")
async def login(data: LoginIn, request: Request, db: AsyncSession = Depends(get_db)):
    res = await db.execute(
        select(Utente).where(
            Utente.username == data.username,
            Utente.istituto_id == data.istituto_id,
            Utente.classe_id == data.classe_id,
        )
    )
    utente = res.scalar_one_or_none()
    if not utente or not verify_password(data.password, utente.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Credenziali non valide")
    request.session["utente"] = {
        "istituto_id": utente.istituto_id,
        "classe_id": utente.classe_id,
        "id": utente.id,
    }
    return {
        "ok": True,
        "ruolo": utente.ruolo,
        "istituto_id": utente.istituto_id,
        "classe_id": utente.classe_id,
    }


@router.post("/logout")
async def logout(request: Request):
    request.session.clear()
    return {"ok": True}


@router.get("/me")
async def me(utente: Utente = Depends(get_current_user)):
    return {
        "id": utente.id,
        "username": utente.username,
        "ruolo": utente.ruolo,
        "istituto_id": utente.istituto_id,
        "classe_id": utente.classe_id,
    }