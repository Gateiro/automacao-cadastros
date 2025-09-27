from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import pyautogui as py
import time

# Importando as constantes do nosso arquivo de configuração
import config

class AutomacaoApplix:
    """
    Classe responsável por automatizar o processo de cadastro de ocorrências no portal Applix.
    """
    def __init__(self):
        """
        Inicializa o navegador e o WebDriverWait.
        """
        self.driver = webdriver.Edge()
        self.wait = WebDriverWait(self.driver, 60)
        self.driver.maximize_window()
        py.PAUSE = 1.75
        print("Navegador iniciado.")

    def _clicar_elemento(self, by, value):
        """
        Função auxiliar para esperar e clicar em um elemento.
        """
        try:
            elemento = self.wait.until(EC.element_to_be_clickable((by, value)))
            # Usar JavaScript para clicar pode ser mais robusto
            self.driver.execute_script("arguments[0].click();", elemento)
            print(f"Elemento clicado com sucesso: {value}")
        except TimeoutException:
            print(f"Erro: Tempo esgotado para encontrar o elemento clicável: {value}")
            raise # Propaga a exceção para que o fluxo principal possa tratá-la

    def fazer_login(self, username, password):
        """
        Acessa o portal e realiza o login.
        """
        self.driver.get(config.URL_PORTAL)
        print("Acessando o site...")
        self.wait.until(EC.visibility_of_element_located((By.ID, config.ID_USERNAME)))
        
        self.driver.find_element(By.ID, config.ID_USERNAME).send_keys(username)
        self.driver.find_element(By.ID, config.ID_PASSWORD).send_keys(password)
        self._clicar_elemento(By.ID, config.XPATH_BOTAO_LOGIN)
        print("Login realizado.")

    def navegar_para_nova_ocorrencia(self):
        """
        Navega através dos menus até a tela de cadastro de nova ocorrência.
        """
        # Entrar no módulo de Atendimento
        self._clicar_elemento(By.XPATH, config.XPATH_LINK_ATENDIMENTOS)
        # O site abre uma nova aba, então precisamos mudar o foco do Selenium
        self.driver.switch_to.window(self.driver.window_handles[1])
        print("Navegou para Atendimentos.")

        # Entrar no módulo de Ocorrências
        self._clicar_elemento(By.XPATH, config.XPATH_MODULO_OCORRENCIAS)
        print("Navegou para Ocorrências.")

        # Entrar na tela de cadastro
        self._clicar_elemento(By.XPATH, config.XPATH_BOTAO_NOVA_OCORRENCIA)
        print("Tela de nova ocorrência aberta.")

    def preencher_formulario(self, dados_linha):
        """
        Preenche os campos do formulário com os dados de uma linha da planilha.
        """
        try:
            # Cliente
            cliente_input = self.wait.until(EC.visibility_of_element_located((By.ID, config.ID_CLIENTE)))
            cliente_input.send_keys(str(dados_linha["Cliente"]))
            # Usar PyAutoGUI para interações de teclado complexas
            py.press('enter')
            time.sleep(1) # Pequena pausa para a UI atualizar
            py.press('down')
            py.press('enter')
            print(f"Cliente '{dados_linha['Cliente']}' preenchido.")
            
            # Email
            select_email = self.wait.until(EC.visibility_of_element_located((By.ID, config.ID_CONTATO_EMAIL)))
            Select(select_email).select_by_visible_text(config.EMAIL_CONTATO)
            print(f"Email '{config.EMAIL_CONTATO}' selecionado.")
            
            # Assunto e Descrição
            self.driver.find_element(By.ID, config.ID_ASSUNTO).send_keys(str(dados_linha["Esquema"]))
            self.driver.find_element(By.ID, config.ID_DESCRICAO).send_keys(".")
            print(f"Assunto '{dados_linha['Esquema']}' preenchido.")
            
            # Categoria
            select_categoria = self.driver.find_element(By.ID, config.ID_CATEGORIA)
            Select(select_categoria).select_by_visible_text(config.TEXTO_CATEGORIA)
            print(f"Categoria '{config.TEXTO_CATEGORIA}' selecionada.")

            # Gravidade
            select_gravidade = self.driver.find_element(By.ID, config.ID_GRAVIDADE)
            Select(select_gravidade).select_by_visible_text(config.TEXTO_GRAVIDADE)
            print(f"Gravidade '{config.TEXTO_GRAVIDADE}' selecionada.")

        except (TimeoutException, NoSuchElementException) as e:
            print(f"Erro ao preencher o formulário: {e}")
            raise

    def salvar_formulario(self):
        """
        Clica no botão para gravar a ocorrência.
        """
        self._clicar_elemento(By.XPATH, config.XPATH_BOTAO_GRAVAR)
        print("Formulário salvo. Ocorrência criada com sucesso!")
        time.sleep(3) # Pausa para observar o resultado

    def fechar(self):
        """
        Fecha o navegador.
        """
        if self.driver:
            self.driver.quit()
            print("Navegador fechado.")