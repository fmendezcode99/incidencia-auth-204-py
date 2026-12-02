import logging
import time

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("auth")


def consultar_usuario_en_bd(username: str, modo_fallido: bool = False) -> dict:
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
    modo_fallido: bool = False,
    reintentos_fallidos: int = 0,
) -> dict:
    if not username or not password:
        logger.warning("2024-11-18 08:34:22 WARN AuthController - Login attempt failed (missing credentials)")
        return {
            "status": 401,
            "mensaje": "Error: credenciales no válidas. Inténtelo nuevamente.",
        }

    if modo_fallido and reintentos_fallidos >= 3:
        logger.error("2024-11-18 08:34:22 ERROR AuthService - Authentication service unavailable")
        return {
            "status": 500,
            "error": "Internal Server Error",
            "mensaje": "Error interno del servidor. Inténtelo nuevamente.",
        }

    try:
        usuario = consultar_usuario_en_bd(username, modo_fallido=modo_fallido)
        if not usuario or not usuario.get("activo"):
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
    except TimeoutError:
        logger.error("2024-11-18 08:34:22 ERROR AuthService - Transient database timeout")
        return {
            "status": 503,
            "mensaje": "Servicio temporalmente no disponible. Intente más tarde.",
        }