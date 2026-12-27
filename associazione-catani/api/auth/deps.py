# api/auth/deps.py
from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from api.db.session import SessionLocal
from api.db.models import Utente


async def get_db() -> AsyncSession:
    async with SessionLocal() as session:
        yield session


async def get_current_user(request: Request, db: AsyncSession = Depends(get_db)) -> Utente:
    dati = request.session.get("utente")
    if not dati:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Non autenticato")
    istituto_id, classe_id, uid = dati["istituto_id"], dati["classe_id"], dati["id"]
    res = await db.execute(
        select(Utente).where(
            Utente.istituto_id == istituto_id,
            Utente.classe_id == classe_id,
            Utente.id == uid,
        )
    )
    utente = res.scalar_one_or_none()
    if not utente or not utente.attivo:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Utente non valido")
    return utente


async def get_moderatore(utente: Utente = Depends(get_current_user)) -> Utente:
    if utente.ruolo not in ("moderatore", "admin"):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Permesso negato")
    return utente


async def get_admin(utente: Utente = Depends(get_current_user)) -> Utente:
    if utente.ruolo != "admin":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Permesso negato")
    return utente