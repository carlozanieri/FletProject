# api/routers/invii.py
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from api.auth.deps import get_db, get_current_user
from api.db.models import Utente, Invio

router = APIRouter(prefix="/api/invii", tags=["invii"])


class InvioIn(BaseModel):
    titolo: str
    contenuto: str


@router.post("")
async def crea_invio(
    data: InvioIn,
    utente: Utente = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    invio = Invio(
        istituto_id=utente.istituto_id,
        classe_id=utente.classe_id,
        utente_id=utente.id,
        titolo=data.titolo,
        contenuto=data.contenuto,
    )
    db.add(invio)
    await db.commit()
    await db.refresh(invio)
    return {
        "istituto_id": invio.istituto_id,
        "classe_id": invio.classe_id,
        "id": invio.id,
        "stato": invio.stato,
    }