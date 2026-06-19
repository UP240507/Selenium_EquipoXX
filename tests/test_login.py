"""Prueba del login exitoso."""

from pages.login_page import LoginPage


def test_login_exitoso(driver, base_url):
    """Verifica que con credenciales válidas aparece el saludo."""
    login = LoginPage(driver, base_url).abrir()
    login.iniciar_sesion("alumno@upa.edu.mx", "Cl4v3UPA")
    assert "Bienvenido" in login.texto_saludo()
