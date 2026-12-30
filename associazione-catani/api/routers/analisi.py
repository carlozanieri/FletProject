# api/routers/analisi.py
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from keep_calm import KeepCalmAnalyzer

from api.auth.deps import get_current_user
from api.db.models import Utente

router = APIRouter(prefix="/api/analisi", tags=["analisi"])

# Carica il modello una volta sola all'avvio
_analyzer = None


def get_analyzer() -> KeepCalmAnalyzer:
    global _analyzer
    if _analyzer is None:
        _analyzer = KeepCalmAnalyzer()
    return _analyzer


class TestoIn(BaseModel):
    testo: str


@router.post("")
async def analizza(
    data: TestoIn,
    utente: Utente = Depends(get_current_user),
):
    analyzer = get_analyzer()
    result = analyzer.analyze(data.testo)
    return {
        "communication_risk": float(result.communication_risk),
        "risk_level": str(result.risk_level.value) if hasattr(result.risk_level, "value") else str(result.risk_level),
        "tones": [
            {"label": str(t.label), "confidence": float(t.confidence)}
            for t in result.tones
        ],
        "intent": str(result.intent),
        "intent_confidence": float(result.intent_confidence),
        "needs_attention": bool(result.needs_attention),
        "explanation": str(result.explanation),
    }