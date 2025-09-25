from selenium import webdriver

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time
navegador = webdriver.Chrome()

navegador.maximize_window()
#navegar para uma pagina
navegador.get('http://localhost:8383/')
# selecionar 1 elemento
# navegador.find_element("class name","minha_clasees_alvo")
username = navegador.find_element("id","adminUsername")
password = navegador.find_element("id","adminPassword")

username.send_keys("desev01@email.com")
password.send_keys("123@123")
    
btn_login = navegador.find_element("id","btn_login")
btn_login.click()
time.sleep(1)
navegador.get('http://localhost:8383/people.php')
time.sleep(1)
navegador.get('http://localhost:8383/person_add.php')

# efeito = navegador.find_element("id","minha_id_alvo")
# efeito.click()
# lista_efeito = navegador.find_elements("class name","minha_classe_alvo")
#lista lista_alvo
time.sleep(2)
