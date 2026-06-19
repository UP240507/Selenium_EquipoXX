"""Demo: time.sleep (malo) vs WebDriverWait (bueno).

Ejecuta con:  python demo_esperas.py
"""

import pathlib
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = (pathlib.Path(__file__).resolve().parent / "app" / "login.html").as_uri()

opts = Options()
opts.add_argument("--headless=new")
opts.add_argument("--no-sandbox")
opts.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=opts)
driver.get(URL)

# ---------- Forma MALA: time.sleep ----------
t0 = time.time()
driver.find_element(By.ID, "usuario").send_keys("alumno@upa.edu.mx")
driver.find_element(By.ID, "clave").send_keys("Cl4v3UPA")
driver.find_element(By.ID, "btn-login").click()
time.sleep(5)  # siempre espera 5 s aunque el resultado llegue en 0.6 s
saludo = driver.find_element(By.ID, "saludo").text
print(f"time.sleep  → {time.time()-t0:.2f} s  |  {saludo}")

# Limpiar para la segunda prueba
driver.get(URL)

# ---------- Forma BUENA: WebDriverWait ----------
t0 = time.time()
wait = WebDriverWait(driver, 10)
driver.find_element(By.ID, "usuario").send_keys("alumno@upa.edu.mx")
driver.find_element(By.ID, "clave").send_keys("Cl4v3UPA")
wait.until(EC.element_to_be_clickable((By.ID, "btn-login"))).click()
saludo = wait.until(
    EC.visibility_of_element_located((By.ID, "saludo"))
).text
print(f"WebDriverWait → {time.time()-t0:.2f} s  |  {saludo}")

driver.quit()
