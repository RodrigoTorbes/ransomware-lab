from pathlib import Path
from cryptography.fernet import Fernet

# Localiza a pasta onde este script está salvo
BASE_DIR = Path(__file__).resolve().parent

# Define os arquivos usados somente no laboratório
ARQUIVO_ORIGINAL = BASE_DIR / "files" / "teste.txt"
ARQUIVO_CRIPTOGRAFADO = BASE_DIR / "files" / "teste.txt.enc"
ARQUIVO_CHAVE = BASE_DIR / "files" / "chave.key"


def criptografar_arquivo():

    # Verifica se o arquivo de teste existe
    if not ARQUIVO_ORIGINAL.exists():
        print("Erro: o arquivo files/teste.txt não foi encontrado.")
        return

    # Gera uma chave de criptografia
    chave = Fernet.generate_key()

    # Salva a chave para permitir a recuperação no laboratório
    ARQUIVO_CHAVE.write_bytes(chave)

    # Cria o objeto de criptografia
    cipher = Fernet(chave)

    # Lê os dados do arquivo original
    dados_originais = ARQUIVO_ORIGINAL.read_bytes()

    # Criptografa os dados
    dados_criptografados = cipher.encrypt(dados_originais)

    # Salva os dados criptografados em outro arquivo
    ARQUIVO_CRIPTOGRAFADO.write_bytes(dados_criptografados)

    print("Criptografia concluída com sucesso.")
    print("Arquivo original preservado: files/teste.txt")
    print("Arquivo criptografado criado: files/teste.txt.enc")
    print("Chave do laboratório criada: files/chave.key")


if __name__ == "__main__":
    criptografar_arquivo()
