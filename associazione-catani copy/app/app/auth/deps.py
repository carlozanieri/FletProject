# app/auth/deps.py
from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import SessionLocal
from app.db.models import Utente


async def get_db() -> AsyncSession:
    async with SessionLocal() as session:
        yield session


async def get_current_user(request: Request, db: AsyncSession = Depends(get_db)) -> Utente:
    """Legge l'id utente dalla sessione server-side (cookie HttpOnly)."""
    uid = request.session.get("uid")
    if not uid:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Non autenticato")
    utente = await db.get(Utente, uid)
    if not utente or not utente.attivo:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Utente non valido")
    return utente


async def get_moderatore(utente: Utente = Depends(get_current_user)) -> Utente:
    if utente.ruolo not in ("moderatore", "admin"):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Permesso negato")
    return utente