# api/routers/tutorial.py
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import os
import uuid

from api.auth.deps import get_db, get_moderatore
from api.db.models import Tutorial, Utente

router = APIRouter(prefix="/api/tutorial", tags=["tutorial"])

UPLOAD_DIR = "uploads/tutorial"
os.makedirs(UPLOAD_DIR, exist_ok=True)


class TutorialIn(BaseModel):
    titolo: str
    descrizione: str = ""
    url_contenuto: str = ""
    ordine: int = 0
    tipo: str = "link"  # "file" | "link"


@router.get("")
async def lista_tutorial(
    istituto_id: str,
    classe_id: str,
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Tutorial).where(
            Tutorial.istituto_id == istituto_id,
            Tutorial.classe_id == classe_id,
        ).order_by(Tutorial.ordine)
    )
    return [
        {"id": t.id, "titolo": t.titolo, "descrizione": t.descrizione,
         "url_contenuto": t.url_contenuto, "ordine": t.ordine}
        for t in res.scalars()
    ]


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    mod: Utente = Depends(get_moderatore),
):
    """Salva il file in uploads/tutorial/ e restituisce il percorso."""
    estensione = os.path.splitext(file.filename)[1]
    nome_sicuro = f"{uuid.uuid4().hex}{estensione}"
    percorso = os.path.join(UPLOAD_DIR, nome_sicuro)
    with open(percorso, "wb") as f:
        content = await file.read()
        f.write(content)
    return {"url_contenuto": f"/uploads/tutorial/{nome_sicuro}"}


@router.post("")
async def crea_tutorial(
    data: TutorialIn,
    mod: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    tutorial = Tutorial(
        istituto_id=mod.istituto_id,
        classe_id=mod.classe_id,
        titolo=data.titolo,
        descrizione=data.descrizione,
        url_contenuto=data.url_contenuto,
        ordine=data.ordine,
    )
    db.add(tutorial)
    await db.commit()
    await db.refresh(tutorial)
    return {
        "id": tutorial.id,
        "titolo": tutorial.titolo,
        "descrizione": tutorial.descrizione,
        "url_contenuto": tutorial.url_contenuto,
        "ordine": tutorial.ordine,
    }


@router.put("/{tutorial_id}")
async def modifica_tutorial(
    tutorial_id: int,
    data: TutorialIn,
    mod: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Tutorial).where(
            Tutorial.istituto_id == mod.istituto_id,
            Tutorial.classe_id == mod.classe_id,
            Tutorial.id == tutorial_id,
        )
    )
    tutorial = res.scalar_one_or_none()
    if not tutorial:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Tutorial non trovato")
    tutorial.titolo = data.titolo
    tutorial.descrizione = data.descrizione
    tutorial.url_contenuto = data.url_contenuto
    tutorial.ordine = data.ordine
    await db.commit()
    await db.refresh(tutorial)
    return {
        "id": tutorial.id,
        "titolo": tutorial.titolo,
        "descrizione": tutorial.descrizione,
        "url_contenuto": tutorial.url_contenuto,
        "ordine": tutorial.ordine,
    }


@router.delete("/{tutorial_id}")
async def elimina_tutorial(
    tutorial_id: int,
    mod: Utente = Depends(get_moderatore),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Tutorial).where(
            Tutorial.istituto_id == mod.istituto_id,
            Tutorial.classe_id == mod.classe_id,
            Tutorial.id == tutorial_id,
        )
    )
    tutorial = res.scalar_one_or_none()
    if not tutorial:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Tutorial non trovato")
    # Se il contenuto è un file locale, cancellalo
    if tutorial.url_contenuto.startswith("/uploads/"):
        percorso = tutorial.url_contenuto.lstrip("/")
        if os.path.exists(percorso):
            os.remove(percorso)
    await db.delete(tutorial)
    await db.commit()
    return {"ok": True}