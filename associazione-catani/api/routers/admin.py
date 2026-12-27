# api/routers/admin.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.auth.deps import get_db, get_admin
from api.auth.security import hash_password
from api.db.models import Utente, Classe

router = APIRouter(prefix="/api/admin", tags=["admin"])


# --- Classi ---

@router.get("/classi")
async def lista_classi(
    admin: Utente = Depends(get_admin),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Classe).where(Classe.istituto_id == admin.istituto_id)
    )
    return [
        {"istituto_id": c.istituto_id, "codice": c.codice, "nome": c.nome}
        for c in res.scalars()
    ]


class ClasseIn(BaseModel):
    codice: str
    nome: str = ""


@router.post("/classi")
async def crea_classe(
    data: ClasseIn,
    admin: Utente = Depends(get_admin),
    db: AsyncSession = Depends(get_db),
):
    esistente = await db.get(Classe, (admin.istituto_id, data.codice))
    if esistente:
        raise HTTPException(status.HTTP_409_CONFLICT, "Classe già esistente")
    classe = Classe(
        istituto_id=admin.istituto_id,
        codice=data.codice,
        nome=data.nome or data.codice,
    )
    db.add(classe)
    await db.commit()
    return {"istituto_id": classe.istituto_id, "codice": classe.codice, "nome": classe.nome}


@router.delete("/classi/{codice}")
async def elimina_classe(
    codice: str,
    admin: Utente = Depends(get_admin),
    db: AsyncSession = Depends(get_db),
):
    classe = await db.get(Classe, (admin.istituto_id, codice))
    if not classe:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Classe non trovata")
    # Verifica che non ci siano utenti nella classe
    res = await db.execute(
        select(Utente).where(
            Utente.istituto_id == admin.istituto_id,
            Utente.classe_id == codice,
        )
    )
    if res.scalars().first():
        raise HTTPException(status.HTTP_409_CONFLICT, "Classe con utenti: eliminare prima gli utenti")
    await db.delete(classe)
    await db.commit()
    return {"ok": True}


# --- Utenti ---

@router.get("/utenti")
async def lista_utenti(
    admin: Utente = Depends(get_admin),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Utente).where(Utente.istituto_id == admin.istituto_id)
    )
    return [
        {"id": u.id, "username": u.username, "ruolo": u.ruolo, "classe_id": u.classe_id}
        for u in res.scalars()
    ]


class UtenteIn(BaseModel):
    username: str
    password: str
    ruolo: str  # studente | moderatore | admin
    classe_id: str


@router.post("/utenti")
async def crea_utente(
    data: UtenteIn,
    admin: Utente = Depends(get_admin),
    db: AsyncSession = Depends(get_db),
):
    if data.ruolo not in ("studente", "moderatore", "admin"):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Ruolo non valido")
    esistente = await db.execute(
        select(Utente).where(Utente.username == data.username)
    )
    if esistente.scalars().first():
        raise HTTPException(status.HTTP_409_CONFLICT, "Username già esistente")
    utente = Utente(
        istituto_id=admin.istituto_id,
        classe_id=data.classe_id,
        username=data.username,
        password_hash=hash_password(data.password),
        ruolo=data.ruolo,
    )
    db.add(utente)
    await db.commit()
    await db.refresh(utente)
    return {
        "id": utente.id,
        "username": utente.username,
        "ruolo": utente.ruolo,
        "classe_id": utente.classe_id,
    }


@router.delete("/utenti/{utente_id}")
async def elimina_utente(
    utente_id: int,
    admin: Utente = Depends(get_admin),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Utente).where(
            Utente.istituto_id == admin.istituto_id,
            Utente.id == utente_id,
        )
    )
    utente = res.scalar_one_or_none()
    if not utente:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Utente non trovato")
    if utente.id == admin.id:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Non puoi eliminare te stesso")
    await db.delete(utente)
    await db.commit()
    return {"ok": True}