# Script provisório para testes de usuário

import keyring
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from dotenv import load_dotenv
import os
import pyautogui as py
import pandas as pd

# Intervalo entre os comandos do pyautogui
py.PAUSE = 1.75

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()
username = os.getenv("USERNAME")
password = os.getenv("PASSWORD")

# Importar planilha de dados
tabela = pd.read_excel('dados.xlsx')
print("Confirme os dados que serão cadastrados: \n" + tabela.to_string())
input("\nPressione ENTER para continuar ou CTRL+C para cancelar o cadastro.")

# Se as credenciais não estiverem no sistema operacional, solicitar ao usuário
if not username or not password:
    username = input("Digite seu nome de usuário Applix: ")
    password = input("Digite sua senha Applix: ")

    # Armazenar as credenciais no sistema operacional
    keyring.set_password("Applix", username, password)
else:
    print("Credenciais carregadas do sistema operacional.")


# Inicializa o navegador

navegador = webdriver.Edge()
navegador.get("https://nuvem.connectuse.com.br/portal.html")
print("Acessando o site...")
time.sleep(3)
wait = WebDriverWait(navegador, 60)
print("Maximizando a tela...")
navegador.maximize_window()

for index, linha in tabela.iterrows():
    try:

        # ETAPA 1: PREENCHER LOGIN
        navegador.find_element(By.ID, "P101_USERNAME").send_keys(username)
        navegador.find_element(By.ID, "P101_PASSWORD").send_keys(password)
        navegador.find_element(By.ID, "B6353694780647014391").click()

        # ETAPA 2: Entrar no módulo de Atendimento
        try:
            xpath = '//a[contains(@class, "a-CardView-fullLink")]//span[contains(text(), "Atendimentos")]'
            elementos = wait.until(EC.visibility_of_all_elements_located((By.XPATH, xpath)))
            for elemento in elementos:
                navegador.execute_script("arguments[0].scrollIntoView();", elemento)
                navegador.execute_script("arguments[0].click();", elemento)
                break
            navegador.switch_to.window(navegador.window_handles[1])
        except Exception as e:
            print(f"Falha ao entrar no módulo de atendimento: {e}")

        # ETAPA 3: Entrar no módulo ocorrências
        try:
            xpath = '//div[@class="a-TreeView-content" and .//a[text()="Ocorrências"]]/span[@class="fa fa fa-clipboard-list"]'
            elementos = wait.until(EC.visibility_of_all_elements_located((By.XPATH, xpath)))
            for elemento in elementos:
                navegador.execute_script("arguments[0].scrollIntoView();", elemento)
                navegador.execute_script("arguments[0].click();", elemento)
                break
        except Exception as e:
            print(f"Falha ao tentar entrar no módulo de ocorrências: {e}")

        # ETAPA 4: Entrar na tela de cadastro de ocorrências
        try:
            xpath = "//button[contains(@class, 't-Button--primary') and .//span[@class='t-Button-label' and text()='Nova Ocorrência']]"
            elementos = wait.until(EC.visibility_of_all_elements_located((By.XPATH, xpath)))
            for elemento in elementos:
                navegador.execute_script("arguments[0].click();", elemento)
                break
        except Exception as e:
            print(f"Falha ao entrar na tela de cadastro de ocorrências: {e}")

        # ETAPA 5: Preencher dados
        try:
            navegador.find_element(By.ID, "P14_NRSEQPESSOA").send_keys(str(linha["Cliente"]))
            py.press('enter')
            for _ in range(2):
                py.press('down')
            py.press('enter')

            # B. SELECIONAR EMAIL (interação com o elemento select)
            try:
                elemento = wait.until(EC.visibility_of_element_located((By.ID, "P14_IDCONTATO")))
                Select(elemento).select_by_visible_text("noc@waytech.com.br")
                print("Encontrado o e-mail")
            except Exception as e:
                print(f"Erro ao selecionar o email: {e}")

            # C. PREENCHER ASSUNTO
            try:
                navegador.find_element(By.ID, "P14_TXASSUNTO").send_keys(str(linha["Esquema"]))
                print("Assunto OK")
                navegador.find_element(By.ID, "P14_TXDESCRICAO").send_keys(".")
                print("Descri OK")
                categoria = navegador.find_element(By.ID, "P14_IDCATEGORIA")
                navegador.execute_script("arguments[0].scrollIntoView({block: 'center'});", categoria)
                wait.until(EC.element_to_be_clickable(categoria))
                categoria = wait.until(EC.visibility_of_element_located((By.ID, "P14_IDCATEGORIA")))
                time.sleep(0.5)
                Select(categoria).select_by_visible_text("CC-Registro")
                print("Categoria OK")
                categoria = navegador.find_element(By.ID, "P14_IDGRAVIDADE")
                navegador.execute_script("arguments[0].scrollIntoView({block: 'center'});", categoria)
                wait.until(EC.element_to_be_clickable(categoria))
                categoria = wait.until(EC.visibility_of_element_located((By.ID, "P14_IDGRAVIDADE")))
                time.sleep(0.5)
                Select(categoria).select_by_visible_text("P4-Nenhuma das anteriores")
                print("Criticidade OK")
            except Exception as e:
                print(f"Erro ao preencher os dados: {e}")

            # ETAPA 6: Botão Gravar
            try:
                xpath = "//button[contains(@class, 't-Button--success') and .//span[@class='t-Button-label' and text()='Gravar']]"
                elementos = wait.until(EC.visibility_of_all_elements_located((By.XPATH, xpath)))
                for elemento in elementos:
                    navegador.execute_script("arguments[0].click();", elemento)

                    break
            except Exception as e:
                print(f"Falha ao gravar: {e}")
            time.sleep(3)
        finally:
            navegador.quit()
    except Exception as e:
        print(f"Erro ao processar a linha {index}: {e}")