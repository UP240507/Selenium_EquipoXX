"""Pruebas data-driven para logins inválidos.

Cada tupla de @parametrize genera una prueba independiente.
El 5.º caso (usuario con mayúsculas) cumple la tarea de la Práctica 6.
"""

import pytest
from pages.login_page import LoginPage


@pytest.mark.parametrize("usuario, clave, mensaje", [
    ("alumno@upa.edu.mx", "malisima",   "Contrasena incorrecta"),
    ("nadie@upa.edu.mx",  "Cl4v3UPA",   "Usuario no existe"),
    ("",                  "Cl4v3UPA",   "El usuario es obligatorio"),
    ("alumno@upa.edu.mx", "",           "La contrasena es obligatoria"),
    ("ALUMNO@UPA.EDU.MX", "Cl4v3UPA",   "Usuario no existe"),  # 5.º caso
])
def test_login_invalido(driver, base_url, usuario, clave, mensaje):
    """Verifica que cada combinación inválida muestra el error esperado."""
    login = LoginPage(driver, base_url).abrir()
    login.iniciar_sesion(usuario, clave)
    assert mensaje in login.texto_error()
