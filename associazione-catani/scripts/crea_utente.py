# scripts/crea_utente.py
import asyncio
import sys

from sqlalchemy import select

from app.db.session import SessionLocal
from app.db.models import Istituto, Classe, Utente
from app.auth.security import hash_password


async def main(istituto_codice, istituto_nome, istituto_localita, istituto_livello,
               classe_codice, username, password, ruolo):
    async with SessionLocal() as db:
        ist = await db.get(Istituto, istituto_codice)
        if not ist:
            ist = Istituto(
                codice=istituto_codice, nome=istituto_nome,
                localita=istituto_localita, livello=istituto_livello,
            )
            db.add(ist)
            await db.flush()
        cls = await db.get(Classe, (istituto_codice, classe_codice))
        if not cls:
            cls = Classe(istituto_id=istituto_codice, codice=classe_codice, nome=classe_codice)
            db.add(cls)
            await db.flush()
        utente = Utente(
            istituto_id=istituto_codice,
            classe_id=classe_codice,
            username=username,
            password_hash=hash_password(password),
            ruolo=ruolo,
        )
        db.add(utente)
        await db.commit()
        await db.refresh(utente)
        print(f"Creato utente {utente.username} ({utente.istituto_id}/{utente.classe_id}, id={utente.id}, ruolo={utente.ruolo})")


if __name__ == "__main__":
    if len(sys.argv) != 9:
        print("Uso: python -m scripts.crea_utente <ist_codice> <ist_nome> <ist_localita> <ist_livello> <classe_codice> <username> <password> <ruolo>")
        sys.exit(1)
    asyncio.run(main(*sys.argv[1:]))