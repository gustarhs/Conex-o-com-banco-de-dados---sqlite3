import csv
import os

PASTA = "arquivos"
CAMINHO_ARQUIVO = os.path.join(PASTA, "biblioteca.csv")
CAMPOS = ["isbn", "titulo", "autor", "genero", "ano_publicacao", "editora", "paginas", "status", "localizacao"]

def inicializar_diretorio():
    if not os.path.exists(PASTA):
        os.makedirs(PASTA)

def salvar_no_arquivo(lista_dados):
    inicializar_diretorio()
    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        escritor.writeheader()  # Escreve a primeira linha (nomes das colunas)
        escritor.writerows(lista_dados) # Escreve todos os livros

def carregar_do_arquivo():
    if os.path.exists(CAMINHO_ARQUIVO):
        with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as a:
            leitor = csv.DictReader(a)
            return list(leitor)