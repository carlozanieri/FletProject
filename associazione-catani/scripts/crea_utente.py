# scripts/crea_utente.py
import asyncio
import sys

from app.db.session import SessionLocal
from app.db.models import Utente
from app.auth.security import hash_password


async def main(username: str, password: str, ruolo: str):
    async with SessionLocal() as db:
        utente = Utente(
            username=username,
            password_hash=hash_password(password),
            ruolo=ruolo,
        )
        db.add(utente)
        await db.commit()
        await db.refresh(utente)
        print(f"Creato utente {utente.username} (id={utente.id}, ruolo={utente.ruolo})")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Uso: python -m scripts.crea_utente <username> <password> <ruolo>")
        sys.exit(1)
    asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3]))