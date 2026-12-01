import logging
import time

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("auth")


def consultar_usuario_en_bd(username: str, modo_fallido: bool = True) -> dict:
    if modo_fallido:
        time.sleep(6.5)
        raise TimeoutError('Timeout while querying table "users"')

    time.sleep(0.08)
    return {
        "id": 42,
        "username": username,
        "activo": True,
    }


def iniciar_sesion(
    username: str,
    password: str,
    modo_fallido: bool = True,
    reintentos_fallidos: int = 0,
) -> dict:
    if modo_fallido and reintentos_fallidos >= 3:
        logger.error("2024-11-18 08:34:22 ERROR AuthService - Error validating user token")
        logger.error('2024-11-18 08:34:22 ERROR DBConnection - Timeout while querying table "users"')
        return {
            "status": 500,
            "error": "Internal Server Error",
            "mensaje": "Error interno del servidor al procesar la autenticación.",
        }

    try:
        usuario = consultar_usuario_en_bd(username, modo_fallido=modo_fallido)
        if not usuario or not usuario.get("activo") or not password:
            logger.warning(f"2024-11-18 08:34:22 WARN AuthController - Login attempt failed for user: {username}")
            return {
                "status": 401,
                "mensaje": "Error: credenciales no válidas. Inténtelo nuevamente.",
            }

        return {
            "status": 200,
            "mensaje": "Inicio de sesión exitoso",
            "usuario": usuario["username"],
        }
    except TimeoutError as exc:
        logger.error("2024-11-18 08:34:22 ERROR AuthService - Error validating user token")
        logger.warning(f"2024-11-18 08:34:22 WARN AuthController - Login attempt failed for user: {username}")
        logger.error(f"2024-11-18 08:34:22 ERROR DBConnection - {exc}")
        return {
            "status": 401,
            "mensaje": "Error: credenciales no válidas. Inténtelo nuevamente.",
        }