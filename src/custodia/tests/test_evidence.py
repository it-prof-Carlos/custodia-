from custodia.evidence import EvidenceChain

KEY = b"clave-solo-de-pruebas-123"


def chain():
    c = EvidenceChain(KEY)
    for i in range(3):
        c.append({"n": i})
    return c


def test_cadena_integra():
    assert chain().verify()


def test_detecta_edicion():
    c = chain()
    c.records[1]["data"]["n"] = 99
    assert not c.verify()


def test_detecta_borrado():
    c = chain()
    del c.records[1]
    assert not c.verify()
