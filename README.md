# 🔐 Entendendo um Ransomware na Prática com Python

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Lab-red)
![Status](https://img.shields.io/badge/Projeto-Educacional-green)

## 📌 Sobre o Projeto

Este projeto foi desenvolvido como parte do desafio **"Entendendo um Ransomware na Prática com Python"** da formação de Cybersecurity da **DIO**.

O objetivo é compreender, em um ambiente controlado de laboratório, como funciona o processo de:

- Criação de uma chave criptográfica;
- Criptografia de arquivos utilizando Python;
- Recuperação dos arquivos através da chave correta;
- Aplicação prática dos conceitos de segurança da informação.

⚠️ **Importante:** Este projeto possui finalidade exclusivamente educacional. Ele foi desenvolvido para estudo de conceitos de criptografia e análise de comportamento de ransomware em ambiente seguro.

---

# 🎯 Objetivos de Aprendizagem

Durante o desenvolvimento deste laboratório foram aplicados conceitos de:

- Programação em Python;
- Manipulação de arquivos;
- Criptografia simétrica;
- Gerenciamento de chaves criptográficas;
- Organização de projetos utilizando Git e GitHub;
- Documentação técnica.

---

# 🛠️ Tecnologias Utilizadas

- Python 3
- Biblioteca Cryptography
- Git
- GitHub

Biblioteca utilizada:

```bash
pip install cryptography
```

---

# 📂 Estrutura do Projeto

```
ransomware-python-lab/
│
├── encrypter.py              # Realiza a criptografia do arquivo de teste
│
├── decrypter.py              # Realiza a recuperação do arquivo criptografado
│
├── files/
│   ├── teste.txt             # Arquivo utilizado no laboratório
│   ├── teste.txt.enc         # Arquivo criptografado
│   ├── chave.key             # Chave gerada para recuperação
│   └── teste_recuperado.txt  # Arquivo recuperado após descriptografia
│
└── README.md
```

---

# ⚙️ Funcionamento do Projeto

## 1️⃣ Processo de Criptografia

O script `encrypter.py` realiza:

1. Verificação da existência do arquivo de teste;
2. Geração de uma chave utilizando Fernet;
3. Armazenamento da chave criptográfica;
4. Leitura do conteúdo do arquivo;
5. Criptografia dos dados;
6. Criação do arquivo criptografado.

Fluxo:

```
teste.txt
    |
    ↓
encrypter.py
    |
    ↓
teste.txt.enc + chave.key
```

---

## 2️⃣ Processo de Descriptografia

O script `decrypter.py` realiza:

1. Localização do arquivo criptografado;
2. Leitura da chave criada anteriormente;
3. Validação da chave;
4. Recuperação dos dados originais;
5. Criação do arquivo recuperado.

Fluxo:

```
teste.txt.enc + chave.key
              |
              ↓
        decrypter.py
              |
              ↓
   teste_recuperado.txt
```

---

# ▶️ Como Executar

## Clonar o repositório

```bash
git clone https://github.com/RodrigoTorbes/ransomware-lab.git
```

Entrar na pasta:

```bash
cd ransomware-python-lab
```

---

## Instalar dependência

```bash
pip install cryptography
```

---

## Executar criptografia

```bash
python3 encrypter.py
```

Saída esperada:

```
Criptografia concluída com sucesso.
Arquivo original preservado: files/teste.txt
Arquivo criptografado criado: files/teste.txt.enc
Chave do laboratório criada: files/chave.key
```

---

## Executar recuperação

```bash
python3 decrypter.py
```

Saída esperada:

```
Descriptografia concluída com sucesso.
Arquivo recuperado criado: files/teste_recuperado.txt
O arquivo criptografado foi preservado.
```

---

# 🔒 Conceitos de Segurança Aplicados

## Criptografia Simétrica

O projeto utiliza o algoritmo Fernet, onde a mesma chave é utilizada para:

- Criptografar os dados;
- Descriptografar os dados.

Representação:

```
              chave

Arquivo ---------------> Arquivo
original               criptografado


Arquivo ---------------> Arquivo
criptografado          recuperado

              chave
```

---

# 🧪 Evidências do Laboratório

Exemplo de execução:

```
$ python3 encrypter.py

Criptografia concluída com sucesso.
Arquivo original preservado: files/teste.txt
Arquivo criptografado criado: files/teste.txt.enc
Chave do laboratório criada: files/chave.key
```

```
$ python3 decrypter.py

Descriptografia concluída com sucesso.
Arquivo recuperado criado: files/teste_recuperado.txt
O arquivo criptografado foi preservado.
```

---

# 📚 Referências

- Desafio DIO - Criando um Ransomware com Python
- Documentação oficial Python
- Documentação da biblioteca Cryptography

---

# 👨‍💻 Autor

**Rodrigo Torbes**

Estudante de Cybersecurity | Desenvolvimento de Sistemas

Áreas de interesse:

- Segurança da Informação
- SOC Analyst
- Pentest
- Automação com Python

---

# ⚠️ Aviso de Uso

Este projeto foi desenvolvido exclusivamente para fins educacionais, em ambiente controlado, com objetivo de estudar conceitos de criptografia e comportamento de ransomware.

Não deve ser utilizado para comprometer sistemas, arquivos ou dados de terceiros.

O uso deste código deve respeitar princípios éticos, autorização prévia e boas práticas de segurança da informação.
