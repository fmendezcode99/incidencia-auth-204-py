# Fase 1: Descripción y Análisis de la Incidencia (#204)

## 1. Identificación del problema
Los usuarios reportan que, al intentar iniciar sesión en la plataforma institucional con credenciales válidas, el sistema arroja el mensaje:
> *"Error: credenciales no válidas. Inténtelo nuevamente."*

Adicionalmente, se observa que:
- El proceso de inicio de sesión tarda entre **6 y 8 segundos**.
- Tras varios intentos fallidos, el sistema devuelve un **error 500**.
- El módulo de autenticación fue actualizado **24 horas antes** del reporte.

## 2. Evidencias técnicas (Logs del servidor)
```text
2024-11-18 08:34:22 ERROR AuthService - Error validating user token
2024-11-18 08:34:22 WARN AuthController - Login attempt failed for user: jgarcia
2024-11-18 08:34:22 ERROR DBConnection - Timeout while querying table "users"