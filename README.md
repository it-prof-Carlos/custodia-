# CustodIA · La recepción que tu agente de IA no puede saltear

Compuerta de control para agentes de IA en hotelería: decide PERMITIR, APROBAR (una persona) o BLOQUEAR cada acción antes de que toque reservas, cerraduras, climatización o cobros.

> Prototipo educativo sobre datos y sistemas **simulados**. No está certificado ni probado en producción.
> Proyecto independiente, sin relación con ninguna cadena, marca u organismo.

## Instalar y probar
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
```
## Demo
```bash
python -m custodia.cli
```
![Salida de la demo](docs/demo.png)

## Panel web
```bash
python -m custodia.app    # abrir http://127.0.0.1:8000
```
![Panel](docs/panel.png)

Estado: v0.2. El conector usa HTTP real contra un sistema **ficticio** local. La identidad (código ligado a la orden y biometría sintética) es **simulada**: el dispositivo y la persona se emulan en el mismo programa. No conectar a sistemas reales ni exponer el panel a una red.

Autor: Carlos Gallardo. Desarrollado con asistencia de IA.
