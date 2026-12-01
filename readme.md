# Resolución de Incidencia de Software #204 — Error de Autenticación

Demostración práctica del proceso completo de atención a una incidencia en producción aplicando mantenimiento correctivo, gestión de configuración, control de versiones en Git, análisis de logs, pruebas automatizadas y cálculo de métricas (**Lead Time** y **MTTR**).

## Descripción del Problema
Tras una actualización realizada 24 horas antes en el módulo de autenticación, los usuarios reportan que al ingresar credenciales válidas reciben el mensaje *"Error: credenciales no válidas. Inténtelo nuevamente."*, con tiempos de respuesta entre 6 y 8 segundos y errores `500` tras múltiples intentos fallidos.

- **Tipo de mantenimiento:** Correctivo
- **Severidad:** Alta / Crítica
- **Prioridad:** Muy alta

## Estructura del Proyecto

```text
incidencia-auth-204-py/
├── docs/
│   ├── fase_1_incidencia.md    # Análisis, logs del servidor y clasificación
│   └── pull_request_204.md     # Documentación de trazabilidad y PR
├── src/
│   ├── auth/
│   │   └── auth_service.py     # Módulo de autenticación corregido
│   ├── demo_video.py           # Simulación comparativa (Antes vs. Después)
│   └── metricas.py             # Cálculo de Lead Time y MTTR
├── tests/
│   └── test_auth.py            # Pruebas unitarias de latencia y validación
└── README.md