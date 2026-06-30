import banco

query = """
INSERT INTO livros
VALUES (
    '123',
    'Python Básico',
    'Gustavo',
    'Programação',
    2026,
    'Novatec',
    350,
    'disponivel',
    'A1'
)
"""
query = """
INSERT INTO livros
VALUES (
    '123',
    'Python Avançado',
    'Gustavo',
    'Programação',
    2026,
    'Novatec',
    350,
    'disponivel',
    'A1'
)
"""
banco.executar(query)

print("Livro cadastrado com sucesso!")