"""Page Object para la pantalla de login de Citas UPA."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Encapsula los localizadores y acciones del formulario de login.

    Ventaja del POM: si cambia un ID en el HTML, solo se modifica aquí,
    no en cada test que use ese elemento.
    """

    # --- Localizadores (tuplas By) ---
    USUARIO = (By.ID, "usuario")
    CLAVE   = (By.ID, "clave")
    BOTON   = (By.ID, "btn-login")
    SALUDO  = (By.ID, "saludo")
    ERROR   = (By.ID, "error")

    def __init__(self, driver, base_url, timeout=10):
        self.driver   = driver
        self.base_url = base_url
        self.wait     = WebDriverWait(driver, timeout)

    def abrir(self):
        """Navega a login.html y espera a que el botón sea clickeable."""
        self.driver.get(self.base_url)
        self.wait.until(EC.element_to_be_clickable(self.BOTON))
        return self  # permite encadenar: LoginPage(d, u).abrir().iniciar_sesion(...)

    def iniciar_sesion(self, usuario, clave):
        """Escribe credenciales y hace clic en Entrar."""
        campo_usuario = self.driver.find_element(*self.USUARIO)
        campo_usuario.clear()
        campo_usuario.send_keys(usuario)

        campo_clave = self.driver.find_element(*self.CLAVE)
        campo_clave.clear()
        campo_clave.send_keys(clave)

        self.wait.until(EC.element_to_be_clickable(self.BOTON)).click()

    def texto_saludo(self):
        """Espera a que aparezca el mensaje de bienvenida y lo devuelve."""
        elem = self.wait.until(EC.visibility_of_element_located(self.SALUDO))
        return elem.text

    def texto_error(self):
        """Espera a que aparezca el mensaje de error y lo devuelve."""
        elem = self.wait.until(EC.visibility_of_element_located(self.ERROR))
        return elem.text
