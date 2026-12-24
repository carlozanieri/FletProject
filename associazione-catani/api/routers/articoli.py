# api/routers/articoli.py
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.auth.deps import get_db
from api.db.models import Articolo

router = APIRouter(prefix="/api/articoli", tags=["articoli"])


@router.get("")
async def lista_articoli(
    istituto_id: str,
    classe_id: str,
    db: AsyncSession = Depends(get_db),
):
    res = await db.execute(
        select(Articolo.id, Articolo.titolo, Articolo.contenuto, Articolo.created_at)
        .where(
            Articolo.istituto_id == istituto_id,
            Articolo.classe_id == classe_id,
            Articolo.pubblicato.is_(True),
        )
        .order_by(Articolo.created_at.desc())
    )
    return [
        {"id": r.id, "titolo": r.titolo, "contenuto": r.contenuto,
         "created_at": r.created_at.isoformat()}
        for r in res
    ]