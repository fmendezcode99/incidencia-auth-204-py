import time
import unittest
from src.auth.auth_service import iniciar_sesion


class TestAutenticacion(unittest.TestCase):
    def test_login_exitoso_y_rapido(self):
        inicio = time.perf_counter()
        respuesta = iniciar_sesion("jgarcia", "ClaveDemoSegura123", modo_fallido=False)
        duracion_ms = (time.perf_counter() - inicio) * 1000

        self.assertEqual(respuesta["status"], 200)
        self.assertLess(duracion_ms, 250, f"El login tardó {duracion_ms:.1f}ms (debe ser < 250ms)")

    def test_credenciales_incompletas_retorna_401(self):
        respuesta = iniciar_sesion("jgarcia", "", modo_fallido=False)
        self.assertEqual(respuesta["status"], 401)


if __name__ == "__main__":
    unittest.main()