"""Page Object para el panel posterior al login (pantalla de bienvenida).

En esta demo, el 'panel' es la misma página login.html después de
autenticarse exitosamente: aparece el saludo y desaparece el formulario
de error.  En una app real, sería otra URL (/panel, /dashboard, etc.).
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PanelPage:
    """Modela la vista que ve el usuario tras un login exitoso."""

    SALUDO    = (By.ID, "saludo")
    ERROR     = (By.ID, "error")
    FORMULARIO = (By.ID, "form-login")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait   = WebDriverWait(driver, timeout)

    # ---------- consultas ----------

    def saludo_visible(self):
        """Devuelve True si el mensaje de bienvenida es visible."""
        elem = self.wait.until(EC.visibility_of_element_located(self.SALUDO))
        return elem.is_displayed()

    def texto_saludo(self):
        """Devuelve el texto del saludo (ej. 'Bienvenido alumno')."""
        elem = self.wait.until(EC.visibility_of_element_located(self.SALUDO))
        return elem.text

    def contiene_nombre(self, nombre):
        """Verifica que el saludo incluya el nombre esperado."""
        return nombre in self.texto_saludo()

    def error_oculto(self):
        """Devuelve True si NO hay mensaje de error visible."""
        elem = self.driver.find_element(*self.ERROR)
        return elem.value_of_css_property("display") == "none"

    def titulo_pagina(self):
        """Devuelve el <title> de la página."""
        return self.driver.title
