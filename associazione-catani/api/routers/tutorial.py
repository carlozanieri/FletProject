# api/routers/tutorial.py
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.auth.deps import get_db
from api.db.models import Tutorial

router = APIRouter(prefix="/api/tutorial", tags=["tutorial"])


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
         "url_contenuto": t.url_contenuto}
        for t in res.scalars()
    ]