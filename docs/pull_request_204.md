# Pull Request: Hotfix Incidencia #204 — Error de autenticación en el sistema

- **Issue relacionado:** #204 (Closes #1)
- **Rama origen:** `hotfix/error-login-204`
- **Rama destino:** `main`

## Qué se cambió
- Se optimizó la consulta a la tabla `users` y el manejo de excepciones en `src/auth/auth_service.py` para evitar que un timeout de base de datos devuelva un falso rechazo de credenciales (`401`).
- Se añadieron pruebas unitarias en `tests/test_auth.py` para validar tiempo de respuesta (`< 250ms`) y códigos HTTP (`200` y `401`).

## Por qué se cambió
Tras la actualización del módulo de autenticación realizada 24 horas antes, la consulta a `users` presentaba timeouts (6–8 segundos), generando falsos mensajes de *"credenciales no válidas"* y errores `500` tras reintentos.

## Evidencia de pruebas
- Ejecución exitosa de `python -m unittest discover -s tests -v`: las 2 pruebas pasan con tiempo de respuesta inferior a `250ms`.

## Impacto esperado
- Restablecimiento inmediato del inicio de sesión en `< 250ms` con respuesta `200 OK`, eliminación del error `500` por saturación y protección de datos sensibles en los registros de log.