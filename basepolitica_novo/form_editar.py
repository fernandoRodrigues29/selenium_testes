from selenium import webdriver

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select # Importante!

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
# navegador.get('http://localhost:8383/people.php')
# time.sleep(1)
navegador.get('http://localhost:8383/person_update.php?id=4867646')

#preencher formularios
inpt_nome = navegador.find_element(By.NAME,"nome")
inpt_nome.clear()
inpt_nome.send_keys("teste123")
time.sleep(.8)
inpt_email = navegador.find_element("id","formtabs-email")
inpt_email.clear()
inpt_email.send_keys("email@email123.com.jj")
time.sleep(.8)
inpt_telefone = navegador.find_element(By.NAME,"tel_1")
inpt_telefone.clear()
inpt_telefone.send_keys("email@email123.com.jj")
time.sleep(.8)
inpt_data_nasc = navegador.find_element(By.NAME,"data_nasc")
inpt_data_nasc.clear()
inpt_data_nasc.send_keys("12051974")
time.sleep(.8)
inpt_estado_civil = navegador.find_element(By.NAME,"id_estado_civil")
select = Select(inpt_estado_civil)
# select.select_by_value("banana")
select.select_by_value(2)
time.sleep(2)
# efeito = navegador.find_element("id","minha_id_alvo")
# efeito.click()
# lista_efeito = navegador.find_elements("class name","minha_classe_alvo")
#lista lista_alvo
# time.sleep(2)
