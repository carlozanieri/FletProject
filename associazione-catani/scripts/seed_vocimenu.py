# scripts/seed_vocimenu.py
import asyncio
import sys

from sqlalchemy import select
from api.db.session import SessionLocal
from api.db.models import VoceMenu

VOCI = [
    # (label, azione, url, ruoli, ordine)
    ("Moderazione", "moderazione", "", "moderatore,admin", 10),
    ("Gestisci tutorial", "gestisci_tutorial", "", "moderatore,admin", 20),
    ("Gestisci utenti", "gestisci_utenti", "", "admin", 30),
    ("Scrivi bozza", "scrivi", "", "tutti", 40),
    ("Logout", "logout", "", "tutti", 50),
]


async def main(istituto_id: str):
    async with SessionLocal() as db:
        for label, azione, url, ruoli, ordine in VOCI:
            esistente = await db.execute(
                select(VoceMenu).where(
                    VoceMenu.istituto_id == istituto_id,
                    VoceMenu.azione == azione,
                )
            )
            if esistente.scalars().first():
                continue
            db.add(VoceMenu(
                istituto_id=istituto_id,
                label=label,
                azione=azione,
                url=url,
                ruoli=ruoli,
                ordine=ordine,
                attiva=True,
            ))
        await db.commit()
        print(f"Voci menu inserite per {istituto_id}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python -m scripts.seed_vocimenu <istituto_id>")
        sys.exit(1)
    asyncio.run(main(sys.argv[1]))