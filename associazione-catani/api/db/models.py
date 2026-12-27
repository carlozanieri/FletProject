# api/db/models.py
from datetime import datetime
from sqlalchemy import String, Text, Boolean, ForeignKey, DateTime, Integer, ForeignKeyConstraint
from sqlalchemy.orm import Mapped, mapped_column

from api.db.session import Base


class Istituto(Base):
    __tablename__ = "istituti"
    codice: Mapped[str] = mapped_column(String(32), primary_key=True)
    nome: Mapped[str] = mapped_column(String(200))
    localita: Mapped[str] = mapped_column(String(200))
    livello: Mapped[str] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Classe(Base):
    __tablename__ = "classi"
    istituto_id: Mapped[str] = mapped_column(ForeignKey("istituti.codice"), primary_key=True)
    codice: Mapped[str] = mapped_column(String(16), primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Utente(Base):
    __tablename__ = "utenti"
    istituto_id: Mapped[str] = mapped_column(ForeignKey("istituti.codice"), primary_key=True)
    classe_id: Mapped[str] = mapped_column(String(16), primary_key=True)
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(64), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    ruolo: Mapped[str] = mapped_column(String(16), default="studente")
    attivo: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    __table_args__ = (
        ForeignKeyConstraint(
            ["istituto_id", "classe_id"],
            ["classi.istituto_id", "classi.codice"],
        ),
    )


class Invio(Base):
    __tablename__ = "invii"
    istituto_id: Mapped[str] = mapped_column(ForeignKey("istituti.codice"), primary_key=True)
    classe_id: Mapped[str] = mapped_column(String(16), primary_key=True)
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    utente_id: Mapped[int] = mapped_column(Integer)
    titolo: Mapped[str] = mapped_column(String(200))
    contenuto: Mapped[str] = mapped_column(Text)
    stato: Mapped[str] = mapped_column(String(16), default="in_attesa")
    data_invio: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    __table_args__ = (
        ForeignKeyConstraint(
            ["istituto_id", "classe_id", "utente_id"],
            ["utenti.istituto_id", "utenti.classe_id", "utenti.id"],
        ),
        ForeignKeyConstraint(
            ["istituto_id", "classe_id"],
            ["classi.istituto_id", "classi.codice"],
        ),
    )


class Articolo(Base):
    __tablename__ = "articoli"
    istituto_id: Mapped[str] = mapped_column(ForeignKey("istituti.codice"), primary_key=True)
    classe_id: Mapped[str] = mapped_column(String(16), primary_key=True)
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    titolo: Mapped[str] = mapped_column(String(200))
    contenuto: Mapped[str] = mapped_column(Text)
    pubblicato: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    __table_args__ = (
        ForeignKeyConstraint(
            ["istituto_id", "classe_id"],
            ["classi.istituto_id", "classi.codice"],
        ),
    )


class Tutorial(Base):
    __tablename__ = "tutorial"
    istituto_id: Mapped[str] = mapped_column(ForeignKey("istituti.codice"), primary_key=True)
    classe_id: Mapped[str] = mapped_column(String(16), primary_key=True)
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    titolo: Mapped[str] = mapped_column(String(200))
    descrizione: Mapped[str] = mapped_column(Text, default="")
    url_contenuto: Mapped[str] = mapped_column(String(500), default="")
    ordine: Mapped[int] = mapped_column(Integer, default=0)
    __table_args__ = (
        ForeignKeyConstraint(
            ["istituto_id", "classe_id"],
            ["classi.istituto_id", "classi.codice"],
        ),
    )


class Consenso(Base):
    __tablename__ = "consensi"
    istituto_id: Mapped[str] = mapped_column(ForeignKey("istituti.codice"), primary_key=True)
    classe_id: Mapped[str] = mapped_column(String(16), primary_key=True)
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    utente_id: Mapped[int] = mapped_column(Integer)
    versione_testo: Mapped[str] = mapped_column(String(32))
    data_accettazione: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    __table_args__ = (
        ForeignKeyConstraint(
            ["istituto_id", "classe_id", "utente_id"],
            ["utenti.istituto_id", "utenti.classe_id", "utenti.id"],
        ),
        ForeignKeyConstraint(
            ["istituto_id", "classe_id"],
            ["classi.istituto_id", "classi.codice"],
        ),
    )

class VoceMenu(Base):
    __tablename__ = "vocimenu"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    istituto_id: Mapped[str] = mapped_column(ForeignKey("istituti.codice"))
    label: Mapped[str] = mapped_column(String(100))
    azione: Mapped[str] = mapped_column(String(50))
    url: Mapped[str] = mapped_column(String(500), default="")
    ruoli: Mapped[str] = mapped_column(String(100))
    ordine: Mapped[int] = mapped_column(Integer, default=0)
    attiva: Mapped[bool] = mapped_column(Boolean, default=True)