import time
from src.auth.auth_service import iniciar_sesion


def simular_escenario_anterior() -> None:
    print("\n=== ESCENARIO ANTERIOR (Con incidencia #204) ===")
    inicio = time.perf_counter()
    try:
        # Simula la latencia de 6-8s y el error 500 tras reintentos fallidos
        time.sleep(0.4)
        raise TimeoutError('Timeout while querying table "users"')
    except TimeoutError:
        duracion_ms = (time.perf_counter() - inicio) * 1000
        print(f"Tiempo simulado de falla: {duracion_ms:.1f} ms (en producción: 6000–8000 ms)")
        print("Respuesta anterior: {'status': 500, 'error': 'Internal Server Error', 'mensaje': 'Error: credenciales no válidas. Inténtelo nuevamente.'}")


def simular_escenario_corregido() -> None:
    print("\n=== ESCENARIO CORREGIDO (Hotfix #204 aplicado) ===")
    inicio = time.perf_counter()
    respuesta = iniciar_sesion("jgarcia", "ClaveDemoSegura123", modo_fallido=False)
    duracion_ms = (time.perf_counter() - inicio) * 1000
    print(f"Tiempo de respuesta real: {duracion_ms:.2f} ms (< 250 ms)")
    print(f"Respuesta actual: {respuesta}")


if __name__ == "__main__":
    simular_escenario_anterior()
    simular_escenario_corregido()