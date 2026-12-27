# api/routers/vocimenu.py
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.auth.deps import get_db, get_current_user
from api.db.models import VoceMenu, Utente

router = APIRouter(prefix="/api/vocimenu", tags=["vocimenu"])


@router.get("")
async def lista_voci(
    utente: Utente = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(VoceMenu).where(
            VoceMenu.istituto_id == utente.istituto_id,
            VoceMenu.attiva.is_(True),
        ).order_by(VoceMenu.ordine)
    )
    voci = []
    for v in res.scalars():
        ruoli = [r.strip() for r in v.ruoli.split(",")]
        if "tutti" in ruoli or utente.ruolo in ruoli:
            voci.append({
                "id": v.id,
                "label": v.label,
                "azione": v.azione,
                "url": v.url,
                "ordine": v.ordine,
            })
    return voci