import banco

livros = banco.consultar("SELECT * FROM livros")

print(livros)