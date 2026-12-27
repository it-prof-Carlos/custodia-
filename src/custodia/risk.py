def level(rights: int, data: int, autonomy: int, irreversibility: int) -> str:
    """ "ALTO" si rights == 2 o la suma >= 5; "MEDIO" si la suma >= 2; si no "BAJO".
    ValueError si algún valor está fuera de 0..2."""
    values = (rights, data, autonomy, irreversibility)
    if any(v not in (0, 1, 2) for v in values):
        raise ValueError("Cada criterio va de 0 a 2")
    if rights == 2 or sum(values) >= 5:
        return "ALTO"
    return "MEDIO" if sum(values) >= 2 else "BAJO"
