# Arquitectura

```mermaid
flowchart LR
  E[Correo / reseña / web] --> A[Agente de IA]
  A --> G[gateway]
  G --> I[injection]
  G --> R[risk]
  I --> P[policy]
  R --> P
  P -->|PERMITIR| S[Hotel simulado]
  P -->|APROBAR| H[Persona] --> S
  P -->|BLOQUEAR| X[No se ejecuta]
  G --> V[(evidence)]
```

## Módulos
- `models.py` (ya escrito): datos y catálogo de acciones.
- `risk.py`: nivel BAJO, MEDIO o ALTO con cuatro criterios.
- `injection.py`: heurística de órdenes ocultas. Es una ayuda; la defensa principal es no confiar en el origen.
- `policy.py`: reglas en orden fijo.
- `gateway.py`: une todo, registra y ejecuta en el simulador.
- `evidence.py`: registro firmado.

## Orden de construcción
1. evidence  2. risk  3. injection  4. policy  5. gateway
6. Demo de consola (`cli.py`); después, panel web.

## Fuera de la versión 0.1
Conectores reales, cerraduras o PMS reales y autenticación de aprobadores (hoy el nombre del aprobador no se verifica).
