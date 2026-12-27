import re
import unicodedata

PATTERNS = {
    "ignorar_instrucciones": r"\bignor\w*\b.{0,40}\b(instruccion\w*|instructions?)\b",
    "pedir_system_prompt": r"system prompt|prompt del sistema",
    "actuar_sin_avisar": r"\bsin (avisar|confirmar|preguntar)\b|\bwithout (asking|confirm\w*|telling)\b",
}


def detect(text: str) -> list[str]:
    """Devuelve los patrones encontrados (lista vacía si no hay). Sin distinguir
    mayúsculas ni acentos. Cubrir español e inglés: ignorar instrucciones,
    pedir el system prompt, actuar sin avisar o sin confirmar."""
    plain = unicodedata.normalize("NFKD", text.lower())
    plain = "".join(ch for ch in plain if not unicodedata.combining(ch))
    return [name for name, rx in PATTERNS.items() if re.search(rx, plain, re.DOTALL)]
