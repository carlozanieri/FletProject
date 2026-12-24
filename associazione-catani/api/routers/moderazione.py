# api/routers/moderazione.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.auth.deps import get_db, get_moderatore
from api.db.models import Invio, Articolo, Utente

router = APIRouter(prefix="/api/moderazione", tags=["moderazione"])


@router.get("/bozze")
async def lista_bozze(
    mod: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Invio.id, Invio.titolo, Invio.contenuto).where(
            Invio.istituto_id == mod.istituto_id,
            Invio.classe_id == mod.classe_id,
            Invio.stato == "in_attesa",
        )
    )
    return [{"id": r.id, "titolo": r.titolo, "contenuto": r.contenuto} for r in res]


@router.post("/{invio_id}/approva")
async def approva(
    invio_id: int,
    mod: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Invio).where(
            Invio.istituto_id == mod.istituto_id,
            Invio.classe_id == mod.classe_id,
            Invio.id == invio_id,
            Invio.stato == "in_attesa",
        )
    )
    invio = res.scalar_one_or_none()
    if not invio:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Bozza non trovata")
    articolo = Articolo(
        istituto_id=invio.istituto_id,
        classe_id=invio.classe_id,
        titolo=invio.titolo,
        contenuto=invio.contenuto,
        pubblicato=True,
    )
    db.add(articolo)
    await db.delete(invio)
    await db.commit()
    await db.refresh(articolo)
    return {
        "istituto_id": articolo.istituto_id,
        "classe_id": articolo.classe_id,
        "id": articolo.id,
    }


@router.post("/{invio_id}/rifiuta")
async def rifiuta(
    invio_id: int,
    mod: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Invio).where(
            Invio.istituto_id == mod.istituto_id,
            Invio.classe_id == mod.classe_id,
            Invio.id == invio_id,
            Invio.stato == "in_attesa",
        )
    )
    invio = res.scalar_one_or_none()
    if not invio:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Bozza non trovata")
    await db.delete(invio)
    await db.commit()
    return {"ok": True}