# CustodIA · Ciberseguridad y Control sobre Sistemas de Agentes IA / SO Distribuidos en Operaciones de Hoteleria Global 

Sistema de control para Agentes de IA en Sistemas Operativos Distribuidos  con operaciones en Hotelería Global : VERIFICA INDETIFICACION decide PERMITIR, APROBAR (una persona) o BLOQUEAR cada acción antes de que toque reservas, cerraduras, climatización o cobros.

> Proyecto independiente, sin relación con ninguna cadena, marca u organismo.

## Instalar y probar
`bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
``
## Demo
```bash
python -m custodia.cli
``
![Salida de la demo](docs/demo.png)

## Panel web
``bash
python -m custodia.app    # abrir http://127.0.0.1:8000
```
<img width="540" height="387" alt="image" src="https://github.com/user-attachments/assets/21d001be-ac13-4cb0-b789-3b5389c801d4" />

<img width="736" height="391" alt="image" src="https://github.com/user-attachments/assets/3fa05d80-00a6-4f16-b414-f767c6cb2b28" />


Estado: v0.2. El conector usa HTTP real contra un sistema **ficticio** local. La identidad (código ligado a la orden y biometría sintética) es **simulada**: el dispositivo y la persona se emulan en el mismo programa. No conectar a sistemas reales ni exponer el panel a una red.

Autor: Carlos Gallardo. 
Cybersecurity  IA Systems  - Inteligencia Estrategica y Corporativa 

Desarrollado  en base a registros en ciberseguridad  con sistema de registros BRECHAR  Argentina .
