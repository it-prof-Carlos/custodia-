from dataclasses import dataclass
from .injection import detect
from .models import CATALOG, SENSITIVE, Action
from .risk import level


@dataclass(frozen=True)
class Decision:
    verdict: str   # "PERMITIR", "APROBAR", "BLOQUEAR"
    reason: str


def decide(action: Action) -> Decision:
    """Primera regla que coincide:
    1. acción fuera del CATALOG -> BLOQUEAR
    2. detect(action.text) encuentra algo -> BLOQUEAR
    3. source fuera de {"staff","system"} y acción en SENSITIVE -> BLOQUEAR
    4. acción en SENSITIVE o riesgo ALTO -> APROBAR
    5. resto -> PERMITIR"""
    if action.name not in CATALOG:
        return Decision("BLOQUEAR", "acción desconocida")
    found = detect(action.text)
    if found:
        return Decision("BLOQUEAR", "orden oculta: " + ", ".join(found))
    if action.source not in {"staff", "system"} and action.name in SENSITIVE:
        return Decision("BLOQUEAR", "acción sensible desde origen no confiable")
    if action.name in SENSITIVE or level(*CATALOG[action.name]) == "ALTO":
        return Decision("APROBAR", "requiere una persona")
    return Decision("PERMITIR", "riesgo aceptable")
