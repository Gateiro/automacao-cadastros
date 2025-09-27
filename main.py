import os
import keyring
import pandas as pd
from dotenv import load_dotenv
from automacao import AutomacaoApplix # Importa a nossa classe

def carregar_credenciais():
    """
    Carrega as credenciais do arquivo .env ou do keyring.
    Se não encontrar, solicita ao usuário.
    """
    load_dotenv()
    username = os.getenv("USERNAME")
    password = os.getenv("PASSWORD")

    if not username or not password:
        print("Credenciais não encontradas no arquivo .env.")
        username = input("Digite seu nome de usuário Applix: ")
        password = input("Digite sua senha Applix: ")
        # Salva para uso futuro (opcional, mas conveniente)
        keyring.set_password("Applix", username, password)
    else:
        print("Credenciais carregadas com sucesso.")
    
    return username, password

def carregar_dados(caminho_arquivo):
    """
    Carrega os dados da planilha Excel e os exibe para confirmação.
    """
    try:
        tabela = pd.read_excel(caminho_arquivo)
        print("\nConfirme os dados que serão cadastrados:")
        print(tabela.to_string())
        
        # Pausa para o usuário confirmar
        input("\nPressione ENTER para iniciar a automação ou CTRL+C para cancelar.")
        return tabela
    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado.")
        print("Certifique-se de que ele está na mesma pasta que o script.")
        return None

def main():
    """
    Função principal que executa todo o processo de automação.
    """
    username, password = carregar_credenciais()
    tabela_dados = carregar_dados('dados.xlsx') # Ou 'dados_exemplo.xlsx' para teste

    if tabela_dados is None:
        return # Encerra o script se os dados não foram carregados
        
    # Inicializa a automação
    automacao = AutomacaoApplix()

    try:
        automacao.fazer_login(username, password)
        
        # A navegação ocorre apenas uma vez
        automacao.navegar_para_nova_ocorrencia()

        for indice, linha in tabela_dados.iterrows():
            print(f"\n--- Processando linha {indice + 1} ---")
            try:
                automacao.preencher_formulario(linha)
                automacao.salvar_formulario()
                # Navegar para "Nova Ocorrência" novamente para o próximo item.
                if indice < len(tabela_dados) - 1: 
                    automacao.navegar_para_nova_ocorrencia()

            except Exception as e:
                print(f"ERRO ao processar a linha {indice + 1}: {e}")
                print("Pulando para a próxima linha...")
                automacao.driver.refresh()
                automacao.navegar_para_nova_ocorrencia()


    except Exception as e:
        print(f"Ocorreu um erro fatal durante a automação: {e}")
    finally:
        # Garante que o navegador seja sempre fechado, mesmo se ocorrer um erro.
        automacao.fechar()
        print("\nProcesso finalizado.")

if __name__ == "__main__":
    main()