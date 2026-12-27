"""Verificación de identidad SIMULADA: código ligado a la orden + biometría sintética.
No usa datos biométricos reales."""
import hashlib
import hmac
import math
import random
import secrets


class Verifier:
    def __init__(self):
        self._people = {}
        self._pending = {}

    def enroll(self, name: str):
        template = [random.uniform(0.1, 1) for _ in range(32)]
        self._people[name] = (secrets.token_bytes(32), template)

    def challenge(self, order: str) -> str:
        nonce = secrets.token_hex(16)
        self._pending[nonce] = order
        return nonce

    def device(self, name: str, order: str, nonce: str, impostor: bool = False):
        """Simula el dispositivo de la persona (o de un impostor)."""
        key, template = self._people[name]
        if impostor:
            return secrets.token_hex(32), [random.uniform(-1, 1) for _ in template]
        return self._code(key, order, nonce), [v + random.uniform(-0.02, 0.02) for v in template]

    def verify(self, name: str, order: str, nonce: str, code: str, sample: list) -> bool:
        if name not in self._people or self._pending.pop(nonce, None) != order:
            return False
        key, template = self._people[name]
        dot = sum(a * b for a, b in zip(template, sample))
        norm = math.hypot(*template) * math.hypot(*sample)
        return hmac.compare_digest(code, self._code(key, order, nonce)) and norm > 0 and dot / norm >= 0.98

    @staticmethod
    def _code(key, order, nonce):
        return hmac.new(key, f"{order}|{nonce}".encode(), hashlib.sha256).hexdigest()
