import os
from cryptography.fernet import Fernet

# Configuração de caminhos dinâmicos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHAVE_PATH = os.path.join(BASE_DIR, "chave.key")
ALVO_DIR = os.path.join(BASE_DIR, "../alvo")

def decriptar():
    if not os.path.exists(CHAVE_PATH):
        print("[!] ERRO: chave.key não encontrada! Impossível recuperar dados.")
        return

    chave = open(CHAVE_PATH, "rb").read()
    f = Fernet(chave)
    
    print(f"[*] Iniciando recuperação na pasta: {os.path.abspath(ALVO_DIR)}")
    
    for arquivo in os.listdir(ALVO_DIR):
        caminho_completo = os.path.join(ALVO_DIR, arquivo)
        
        if os.path.isfile(caminho_completo):
            with open(caminho_completo, "rb") as file:
                dados_criptografados = file.read()
            
            try:
                # Descriptografando
                dados_originais = f.decrypt(dados_criptografados)
                
                with open(caminho_completo, "wb") as file:
                    file.write(dados_originais)
                print(f"    [+] Arquivo restaurado: {arquivo}")
            except Exception as e:
                print(f"    [x] Falha ao decriptar {arquivo}. Chave inválida.")

if __name__ == "__main__":
    decriptar()
    print("\n[STATUS] Sistema recuperado")