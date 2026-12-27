"""Cadena de evidencia firmada. Usar solo hmac, hashlib y json."""
import hashlib
import hmac
import json



class EvidenceChain:
    def __init__(self, key: bytes):
        if len(key) < 16:
            raise ValueError("La clave debe tener al menos 16 bytes")
        self.key = key
        self.records: list[dict] = []

    @staticmethod
    def _canon(body: dict) -> str:
        return json.dumps(body, sort_keys=True, ensure_ascii=False)

    def _mac(self, body: dict) -> str:
        return hmac.new(self.key, self._canon(body).encode(), hashlib.sha256).hexdigest()

    def append(self, data: dict) -> dict:
        """Agrega {"prev", "data", "mac"}. mac = HMAC-SHA256 hex del JSON
        canónico (sort_keys) de {"prev", "data"}. El primer prev es "0"*64."""
        body = {"prev": self.records[-1]["mac"] if self.records else "0" * 64, "data": data}
        record = json.loads(self._canon(body))
        record["mac"] = self._mac(body)
        self.records.append(record)
        return record

    def verify(self) -> bool:
        """False si se alteró o quitó un registro intermedio. Comparar con
        hmac.compare_digest. Límite: no detecta que se corte el final."""
        prev = "0" * 64
        for r in self.records:
            body = {"prev": r["prev"], "data": r["data"]}
            if r["prev"] != prev or not hmac.compare_digest(r["mac"], self._mac(body)):
                return False
            prev = r["mac"]
        return True
