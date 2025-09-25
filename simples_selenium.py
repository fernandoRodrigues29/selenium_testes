from selenium import webdriver
import time
navegador = webdriver.Chrome()

navegador.maximize_window()
#navegar para uma pagina
#navegador.get('url')
# selecionar 1 elemento
# navegador.find_element("class name","minha_clasees_alvo")
# navegador.find_element("id","minha_id_alvo")
# efeito = navegador.find_element("id","minha_id_alvo")
# efeito.click()
# lista_efeito = navegador.find_elements("class name","minha_classe_alvo")
#lista lista_alvo
time.sleep(10)
