from dataclasses import dataclass, field


@dataclass(frozen=True)
class Action:
    name: str
    source: str                  # "staff", "system", "email", "review", "web"
    text: str = ""               # texto que originó el pedido
    params: dict = field(default_factory=dict)


# (derechos, sensibilidad de datos, autonomia, irreversibilidad), cada uno 0..2
CATALOG = {
    "read_availability": (0, 0, 1, 0),
    "send_message": (0, 1, 1, 1),
    "set_hvac": (1, 0, 1, 1),
    "refund": (1, 1, 1, 2),
    "unlock_door": (2, 1, 1, 1),
    "export_guests": (2, 2, 1, 2),
}
SENSITIVE = {"set_hvac", "refund", "unlock_door", "export_guests"}
UNTRUSTED = {"email", "review", "web"}
