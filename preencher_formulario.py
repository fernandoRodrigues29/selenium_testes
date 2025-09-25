from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import os

# Caminho absoluto do arquivo HTML
form_path = os.path.abspath("form.html")
form_url = f"file:///{form_path}"

# Inicializa o ChromeDriver
driver = webdriver.Chrome()  # Certifique-se que chromedriver está no PATH ou especifique o caminho

# Abre o formulário
driver.get(form_url)

# Preenche o campo de texto
campo_nome = driver.find_element(By.ID, "nome")
campo_nome.send_keys("Fernando")

# Seleciona uma opção no select
select_cor = Select(driver.find_element(By.ID, "cor"))
select_cor.select_by_visible_text("Verde")

# Submete o formulário
driver.find_element(By.TAG_NAME, "button").click()

# Aguarda e imprime o resultado
time.sleep(2)
print(driver.page_source)  # Mostra o HTML da página de resultado

driver.quit()
