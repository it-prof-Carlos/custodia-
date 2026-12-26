from .evidence import EvidenceChain
from .models import Action
from .policy import decide


class Gateway:
    def __init__(self, chain: EvidenceChain):
        self.chain = chain
        self.executed: list[str] = []      # hotel simulado

    def handle(self, action: Action, approver: str | None = None) -> bool:
        """Decide, ejecuta (agrega action.name a executed) si es PERMITIR, o
        APROBAR con approver. BLOQUEAR nunca se ejecuta. Registra SIEMPRE
        {action, source, verdict, reason, approver, executed}. No guardar
        text ni params (pueden tener datos personales)."""
        d = decide(action)
        run = d.verdict == "PERMITIR" or (d.verdict == "APROBAR" and bool(approver))
        if run:
            self.executed.append(action.name)
        self.chain.append({"action": action.name, "source": action.source, "verdict": d.verdict,
                           "reason": d.reason, "approver": approver, "executed": run})
        return run
