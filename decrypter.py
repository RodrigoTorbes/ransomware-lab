from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken

# Localiza a pasta onde este script está salvo
BASE_DIR = Path(__file__).resolve().parent

# Define os arquivos usados no laboratório
ARQUIVO_CRIPTOGRAFADO = BASE_DIR / "files" / "teste.txt.enc"
ARQUIVO_CHAVE = BASE_DIR / "files" / "chave.key"
ARQUIVO_RECUPERADO = BASE_DIR / "files" / "teste_recuperado.txt"


def descriptografar_arquivo():

    # Verifica se o arquivo criptografado existe
    if not ARQUIVO_CRIPTOGRAFADO.exists():
        print("Erro: o arquivo files/teste.txt.enc não foi encontrado.")
        return

    # Verifica se a chave existe
    if not ARQUIVO_CHAVE.exists():
        print("Erro: o arquivo files/chave.key não foi encontrado.")
        return

    # Lê a chave criada pelo encrypter.py
    chave = ARQUIVO_CHAVE.read_bytes()

    # Cria o objeto de descriptografia
    cipher = Fernet(chave)

    # Lê os dados criptografados
    dados_criptografados = ARQUIVO_CRIPTOGRAFADO.read_bytes()

    try:
        # Descriptografa os dados
        dados_recuperados = cipher.decrypt(dados_criptografados)

        # Salva o conteúdo recuperado em um novo arquivo
        ARQUIVO_RECUPERADO.write_bytes(dados_recuperados)

        print("Descriptografia concluída com sucesso.")
        print("Arquivo recuperado criado: files/teste_recuperado.txt")
        print("O arquivo criptografado foi preservado.")

    except InvalidToken:
        print("Erro: a chave não corresponde ao arquivo criptografado.")


if __name__ == "__main__":
    descriptografar_arquivo()
