# app/api/moderazione.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.deps import get_db, get_moderatore
from app.db.models import Invio, Articolo, Utente

router = APIRouter(prefix="/api/moderazione", tags=["moderazione"])


@router.get("/bozze")
async def lista_bozze(
    _: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    # Solo contenuto e id: nessun utente_id, nessun data_invio
    res = await db.execute(
        select(Invio.id, Invio.titolo, Invio.contenuto).where(Invio.stato == "in_attesa")
    )
    return [{"id": r.id, "titolo": r.titolo, "contenuto": r.contenuto} for r in res]


@router.post("/{invio_id}/approva")
async def approva(
    invio_id: int,
    _: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    invio = await db.get(Invio, invio_id)
    if not invio or invio.stato != "in_attesa":
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Bozza non trovata")
    articolo = Articolo(titolo=invio.titolo, contenuto=invio.contenuto, pubblicato=True)
    db.add(articolo)
    await db.delete(invio)          # la bozza sparisce: nessuna traccia residua
    await db.commit()
    await db.refresh(articolo)
    return {"articolo_id": articolo.id}


@router.post("/{invio_id}/rifiuta")
async def rifiuta(
    invio_id: int,
    _: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    invio = await db.get(Invio, invio_id)
    if not invio or invio.stato != "in_attesa":
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Bozza non trovata")
    await db.delete(invio)
    await db.commit()
    return {"ok": True}