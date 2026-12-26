import json
import threading
import urllib.error
import urllib.request

import pytest
from custodia.app import App
from custodia.identity import Verifier
from custodia.webpanel import make_server


def test_identidad():
    v = Verifier()
    v.enroll("a")
    nonce = v.challenge("orden1")
    code, sample = v.device("a", "orden1", nonce)
    assert v.verify("a", "orden1", nonce, code, sample)
    assert not v.verify("a", "orden1", nonce, code, sample)  # no se reutiliza
    nonce = v.challenge("orden1")
    code, sample = v.device("a", "orden1", nonce, impostor=True)
    assert not v.verify("a", "orden1", nonce, code, sample)


@pytest.mark.parametrize("who,executed", [("ninguna", False), ("impostor", False), ("valida", True)])
def test_aprobacion_y_conector(who, executed):
    app = App()
    app.run(3, who)
    assert app.chain.records[-1]["data"]["executed"] is executed
    assert len(app.received) == int(executed)


def test_panel():
    server = make_server(App(), 0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    assert b"<title>" in opener.open(url + "/").read()
    req = urllib.request.Request(url + "/api/run", json.dumps({"case": 0, "identity": "ninguna"}).encode(),
                                 {"Content-Type": "application/json"})
    assert json.load(opener.open(req))["intact"]
    with pytest.raises(urllib.error.HTTPError):
        opener.open(urllib.request.Request(url + "/api/run", b"x=1"))
    server.shutdown()
