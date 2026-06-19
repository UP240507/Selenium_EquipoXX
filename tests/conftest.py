"""Fixtures y hooks compartidos por todas las pruebas.

- driver:   abre/cierra Chrome (headless si HEADLESS=1).
- base_url: ruta file:// al login.html de la demo.
- hook:     guarda un PNG cuando una prueba falla.
"""

import os
import pathlib
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


# ---------- fixtures ----------

@pytest.fixture
def driver():
    """Crea un WebDriver de Chrome y lo cierra al terminar el test."""
    opts = Options()

    # Si la variable HEADLESS=1 existe, corre sin ventana (para CI).
    if os.environ.get("HEADLESS", "0") == "1":
        opts.add_argument("--headless=new")

    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")

    navegador = webdriver.Chrome(options=opts)
    navegador.implicitly_wait(0)  # solo usaremos esperas explícitas
    yield navegador
    navegador.quit()


@pytest.fixture
def base_url():
    """Devuelve la URL file:// del login.html de la demo."""
    ruta = pathlib.Path(__file__).resolve().parent.parent / "app" / "login.html"
    return ruta.as_uri()


# ---------- hook: captura al fallar ----------

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Guarda una captura de pantalla PNG si la prueba falla."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            nombre = f"fallo_{item.name}.png"
            driver.save_screenshot(nombre)
            print(f"\n📸  Captura guardada: {nombre}")
