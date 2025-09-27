# Automação de Cadastro de Ocorrências no Portal Applix

## 📝 Descrição

Este projeto é um script de automação em Python desenvolvido para otimizar o processo de cadastro de ocorrências repetitivas no portal de atendimento da Applix. Utilizando Selenium para automação web e Pandas para manipulação de dados, o script lê informações de uma planilha Excel e as insere automaticamente no sistema, economizando tempo e reduzindo erros manuais.

Este projeto foi criado como parte do meu portfólio de desenvolvedor, demonstrando habilidades em automação de processos, desenvolvimento em Python e boas práticas de programação.

## ✨ Funcionalidades

* Login automático e seguro no portal, utilizando credenciais armazenadas de forma segura.
* Navegação inteligente através dos menus do sistema.
* Leitura de dados a partir de uma planilha Excel (`.xlsx`).
* Cadastro em lote de múltiplas ocorrências de uma só vez.
* Estrutura de código limpa, modular e de fácil manutenção.

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Selenium**: Para automação e controle do navegador.
* **Pandas**: Para leitura e manipulação de dados da planilha.
* **Python-dotenv**: Para gerenciamento de variáveis de ambiente.
* **Keyring**: Para armazenamento seguro de credenciais no sistema operacional.
* **PyAutoGUI**: Para interações de teclado que complementam o Selenium.

## 🚀 Como Executar o Projeto

Siga os passos abaixo para configurar e executar a automação em sua máquina local.

### Pré-requisitos

* Python 3.8 ou superior instalado.
* Navegador Microsoft Edge (o script utiliza o `EdgeDriver`).
* Git (para clonar o repositório).

### Instalação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
    cd seu-repositorio
    ```

2.  **Crie um ambiente virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

### Configuração

1.  **Credenciais de Acesso:**
    Crie um arquivo chamado `.env` na raiz do projeto e adicione suas credenciais:
    ```
    USERNAME="seu_usuario_applix"
    PASSWORD="sua_senha_applix"
    ```
    *Obs: O arquivo `.env` está no `.gitignore`, então suas credenciais nunca serão enviadas para o repositório.*

2.  **Dados de Cadastro:**
    Renomeie o arquivo `dados_exemplo.xlsx` para `dados.xlsx` e preencha com os dados que você deseja cadastrar, mantendo as colunas `Cliente` e `Esquema`.

### Execução

Para iniciar a automação, simplesmente execute o script `main.py` no seu terminal:

```bash
python main.py