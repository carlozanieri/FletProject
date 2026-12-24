# app/api/tutorial.py
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.deps import get_db
from app.db.models import Tutorial

router = APIRouter(prefix="/api/tutorial", tags=["tutorial"])


@router.get("")
async def lista_tutorial(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Tutorial).order_by(Tutorial.ordine))
    return [
        {"id": t.id, "titolo": t.titolo, "descrizione": t.descrizione,
         "url_contenuto": t.url_contenuto}
        for t in res.scalars()
    ]