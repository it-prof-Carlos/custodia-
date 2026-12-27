"""Panel web local (solo biblioteca estándar). Escucha únicamente en 127.0.0.1."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = """<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__</title>
<style>body{background:#0d121e;color:#e1e8f0;font:15px system-ui;max-width:980px;margin:auto;padding:20px}
h1{margin:0;color:__COLOR__}small{color:#93a4bd}.card{background:#172033;border-radius:10px;padding:14px;margin-top:14px}
button,select{font:inherit;padding:8px 12px;margin:4px;border-radius:6px;border:1px solid #3a4a6b;background:#22304d;color:#fff}
table{width:100%;border-collapse:collapse}td,th{padding:6px;border-bottom:1px solid #2b3854;text-align:left}
.PERMITIR,.ACEPTAR{color:#78dcb4}.APROBAR{color:#ffc85a}.BLOQUEAR,.RECHAZAR{color:#ff7070}</style>
<h1>__TITLE__</h1><small>__SCOPE__</small>
<div class="card">Identidad de quien aprueba (biometría simulada):
<select id="who"><option value="ninguna">sin aprobador</option><option value="valida">persona válida</option>
<option value="impostor">impostor</option></select><div id="cases"></div></div>
<div class="card" id="extra"></div>
<div class="card">Evidencia firmada: <b id="ok"></b><table><thead><tr><th>Caso</th><th>Veredicto</th>
<th>Identidad</th><th>Ejecutado</th><th>Conector</th></tr></thead><tbody id="log"></tbody></table></div>
<script>
const el=(t,x,c)=>{const e=document.createElement(t);e.textContent=x;if(c)e.className=c;return e};
function draw(s){ok.textContent=s.intact?"cadena íntegra":"ALTERADA";log.replaceChildren();
 for(const r of s.log){const tr=el("tr","");[r.case,r.verdict,r.identity,r.executed?"sí":"no",r.connector]
 .forEach((v,i)=>tr.append(el("td",v,i==1?r.verdict:"")));log.prepend(tr)}
 extra.replaceChildren(el("div",s.info));
 if(s.curve){const y=t=>150-(t-18)*7,p=s.curve.map((t,i)=>(i*90)+","+y(t)).join(" ");
 extra.insertAdjacentHTML("beforeend",`<svg viewBox="0 -20 920 190" width="100%">
 <line x1="0" x2="900" y1="${y(27)}" y2="${y(27)}" stroke="#ff7070" stroke-dasharray="6"/>
 <text x="760" y="${y(27)-5}" fill="#ff7070">límite 27 °C</text>
 <polyline points="${p}" fill="none" stroke="#78beff" stroke-width="3"/></svg>`)}}
async function run(i){const r=await fetch("/api/run",{method:"POST",headers:{"Content-Type":"application/json"},
 body:JSON.stringify({case:i,identity:who.value})});draw(await r.json())}
fetch("/api/state").then(r=>r.json()).then(s=>{s.cases.forEach((c,i)=>{const b=el("button",c);b.onclick=()=>run(i);cases.append(b)});draw(s)});
</script></html>"""


def make_server(app, port: int = 8000):
    class Handler(BaseHTTPRequestHandler):
        def _send(self, body: bytes, kind: str):
            self.send_response(200)
            self.send_header("Content-Type", kind + "; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)

        def _local(self):
            return self.headers.get("Host", "").split(":")[0] in ("127.0.0.1", "localhost")

        def do_GET(self):
            if not self._local():
                return self.send_error(403)
            if self.path == "/":
                page = PAGE.replace("__TITLE__", app.title).replace("__SCOPE__", app.scope).replace("__COLOR__", app.color)
                return self._send(page.encode(), "text/html")
            if self.path == "/api/state":
                return self._send(json.dumps(app.state()).encode(), "application/json")
            self.send_error(404)

        def do_POST(self):
            if not self._local() or self.headers.get("Content-Type") != "application/json" or self.path != "/api/run":
                return self.send_error(403)
            try:
                data = json.loads(self.rfile.read(min(int(self.headers["Content-Length"]), 1000)))
                i, who = data["case"], data["identity"]
                if type(i) is not int or not 0 <= i < len(app.cases) or who not in ("ninguna", "valida", "impostor"):
                    raise ValueError
            except (ValueError, KeyError, TypeError):
                return self.send_error(400)
            app.run(i, who)
            self._send(json.dumps(app.state()).encode(), "application/json")

        def log_message(self, *args):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)
