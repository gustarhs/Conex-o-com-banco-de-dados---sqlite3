import banco
query = """
create table livros (
    isbn TEXT PRIMARY KEY,
    titulo TEXT NOT NULL,
    autor TEXT NOT NULL,
    genero TEXT,
    ano_publicacao INTEGER,
    editora TEXT,
    paginas INTEGER,
    status TEXT,
    localizacao TEXT
)
"""

banco.executar(query)

print("OK")