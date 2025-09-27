# URL do portal
URL_PORTAL = "https://nuvem.connectuse.com.br/portal.html"

# Seletores de ID
ID_USERNAME = "P101_USERNAME"
ID_PASSWORD = "P101_PASSWORD"
ID_CLIENTE = "P14_NRSEQPESSOA"
ID_CONTATO_EMAIL = "P14_IDCONTATO"
ID_ASSUNTO = "P14_TXASSUNTO"
ID_DESCRICAO = "P14_TXDESCRICAO"
ID_CATEGORIA = "P14_IDCATEGORIA"
ID_GRAVIDADE = "P14_IDGRAVIDADE"

# Seletores de XPath
XPATH_BOTAO_LOGIN = "//button[contains(@class, 't-Button--hot') and .//span[text()='Entrar']]"
XPATH_LINK_ATENDIMENTOS = '//a[contains(@class, "a-CardView-fullLink")]//span[contains(text(), "Atendimentos")]'
XPATH_MODULO_OCORRENCIAS = '//div[@class="a-TreeView-content" and .//a[text()="Ocorrências"]]/span[@class="fa fa fa-clipboard-list"]'
XPATH_BOTAO_NOVA_OCORRENCIA = "//button[contains(@class, 't-Button--primary') and .//span[@class='t-Button-label' and text()='Nova Ocorrência']]"
XPATH_BOTAO_GRAVAR = "//button[contains(@class, 't-Button--success') and .//span[@class='t-Button-label' and text()='Gravar']]"

# Dados fixos do formulário
EMAIL_CONTATO = "noc@waytech.com.br"
TEXTO_CATEGORIA = "CC-Registro"
TEXTO_GRAVIDADE = "P4-Nenhuma das anteriores"