"""Pruebas del panel posterior al login.

Usa PanelPage (Page Object nuevo) para verificar elementos
después de una autenticación exitosa.
Incluye una prueba data-driven con 3+ conjuntos de datos (entregable #3).
"""

import pytest
from pages.login_page import LoginPage
from pages.panel_page import PanelPage


# ---------- prueba básica ----------

def test_panel_muestra_saludo(driver, base_url):
    """Tras login exitoso, el saludo debe ser visible."""
    LoginPage(driver, base_url).abrir().iniciar_sesion(
        "alumno@upa.edu.mx", "Cl4v3UPA"
    )
    panel = PanelPage(driver)
    assert panel.saludo_visible()


def test_panel_sin_error(driver, base_url):
    """Tras login exitoso, NO debe haber mensaje de error."""
    LoginPage(driver, base_url).abrir().iniciar_sesion(
        "alumno@upa.edu.mx", "Cl4v3UPA"
    )
    panel = PanelPage(driver)
    assert panel.error_oculto()


def test_panel_titulo_pagina(driver, base_url):
    """El título de la página debe contener 'Citas UPA'."""
    LoginPage(driver, base_url).abrir().iniciar_sesion(
        "alumno@upa.edu.mx", "Cl4v3UPA"
    )
    panel = PanelPage(driver)
    assert "Citas UPA" in panel.titulo_pagina()


# ---------- prueba data-driven (entregable #3) ----------

@pytest.mark.parametrize("usuario, clave, texto_esperado", [
    ("alumno@upa.edu.mx", "Cl4v3UPA", "Bienvenido alumno"),
    ("alumno@upa.edu.mx", "Cl4v3UPA", "Bienvenido"),
    ("alumno@upa.edu.mx", "Cl4v3UPA", "alumno"),
])
def test_panel_saludo_contiene(driver, base_url, usuario, clave, texto_esperado):
    """Verifica que el saludo incluya distintas subcadenas esperadas."""
    LoginPage(driver, base_url).abrir().iniciar_sesion(usuario, clave)
    panel = PanelPage(driver)
    assert texto_esperado in panel.texto_saludo()
