# app/db/models.py
from datetime import datetime
from sqlalchemy import String, Text, Boolean, ForeignKey, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Utente(Base):
    __tablename__ = "utenti"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(64), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    ruolo: Mapped[str] = mapped_column(String(16), default="studente")  # studente|moderatore|admin
    attivo: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Invio(Base):
    """Bozza: qui c'è l'utente_id, visibile SOLO all'admin."""
    __tablename__ = "invii"
    id: Mapped[int] = mapped_column(primary_key=True)
    utente_id: Mapped[int] = mapped_column(ForeignKey("utenti.id"))
    titolo: Mapped[str] = mapped_column(String(200))
    contenuto: Mapped[str] = mapped_column(Text)
    stato: Mapped[str] = mapped_column(String(16), default="in_attesa")  # in_attesa|approvato|rifiutato
    data_invio: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Articolo(Base):
    """Articolo pubblicato: NESSUN riferimento all'autore."""
    __tablename__ = "articoli"
    id: Mapped[int] = mapped_column(primary_key=True)
    titolo: Mapped[str] = mapped_column(String(200))
    contenuto: Mapped[str] = mapped_column(Text)
    pubblicato: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Tutorial(Base):
    __tablename__ = "tutorial"
    id: Mapped[int] = mapped_column(primary_key=True)
    titolo: Mapped[str] = mapped_column(String(200))
    descrizione: Mapped[str] = mapped_column(Text, default="")
    url_contenuto: Mapped[str] = mapped_column(String(500), default="")
    ordine: Mapped[int] = mapped_column(Integer, default=0)


class Consenso(Base):
    """Traccia l'accettazione del meccanismo (punto 3 del capitolato)."""
    __tablename__ = "consensi"
    id: Mapped[int] = mapped_column(primary_key=True)
    utente_id: Mapped[int] = mapped_column(ForeignKey("utenti.id"))
    versione_testo: Mapped[str] = mapped_column(String(32))
    data_accettazione: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)