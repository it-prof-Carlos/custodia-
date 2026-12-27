# CustodIA · Ciberseguridad y Control sobre Sistemas de Agentes IA / SO Distribuidos en Operaciones de Hotelería Global

Sistema de control para Agentes de IA en Sistemas Operativos Distribuidos con operaciones en Hotelería Global: **VERIFICA IDENTIFICACIÓN** y decide **PERMITIR**, **APROBAR** (una persona) o **BLOQUEAR** cada acción antes de que toque reservas, cerraduras, climatización o cobros.

> Proyecto independiente, sin relación con ninguna cadena, marca u organismo.

<p align="center">
  <img width="540" height="387" alt="Agentes de IA y consola de control" src="https://github.com/user-attachments/assets/21d001be-ac13-4cb0-b789-3b5389c801d4" />
</p>

## Instalar y probar

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
```

## Demo

```bash
python -m custodia.cli
```

<p align="center">
  <img width="736" height="391" alt="Prueba de seguridad y métricas de control CustodIA" src="https://github.com/user-attachments/assets/3fa05d80-00a6-4f16-b414-f767c6cb2b28" />
</p>

## Panel web

```bash
python -m custodia.app
# abrir http://127.0.0.1:8000
```

## Estado y alcance

Estado: `v0.2`. El conector usa HTTP real contra un sistema **ficticio** local. La identidad (código ligado a la orden y biometría sintética) es **simulada**: el dispositivo y la persona se emulan en el mismo programa. No conectar a sistemas reales ni exponer el panel a una red.

Cada persona u organización puede adaptar el prototipo bajo licencia MIT reemplazando los endpoints, reglas y catálogos ficticios dentro de `src/custodia/` (`connectors.py`, `policy.py` e `identity.py`) en entornos de prueba controlados.

## Autor

**Carlos Gallardo**  
Cybersecurity IA Systems - Inteligencia Estratégica y Corporativa

Este trabajo toma como base registros de ciberseguridad gestionados con BRECHAR Argentina – Banco de Datos Públicos bajo normativas  SIGEN  – Registros en Auditorias Publicas Diciembre 2026

#Ciberseguridad #AgentesIA #AISecurity #SistemasDistribuidos #GobernanzaIA #BRECHAR
