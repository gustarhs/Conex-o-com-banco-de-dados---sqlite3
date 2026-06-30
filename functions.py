import dados

biblioteca = dados.carregar_do_arquivo()

def cadastrar(form_dados):
    print("\n--- CADASTRO CSV ---")
    isbn = form_dados['isbn']
    
    if any(l['isbn'] == isbn for l in biblioteca):
        return "❌ Erro: ISBN já existe!"

    try:
        livro = {
            "isbn": isbn,
            "titulo": form_dados['titulo'],
            "autor": form_dados['autor'],
            "genero": form_dados['genero'],
            "ano_publicacao": int(form_dados['ano_publicacao']),
            "editora": form_dados['editora'],
            "paginas": int(form_dados['paginas']),
            "status": "disponivel",
            "localizacao": form_dados['localizacao']
        }
        
        biblioteca.append(livro)
        dados.salvar_no_arquivo(biblioteca)
        return "✔ Salvo no arquivo CSV!"
    except ValueError:
        return "❌ Erro: Ano e Páginas devem ser números."

def listar():
    if not biblioteca:
        return "Acervo vazio."
    return biblioteca

def pesquisar(isbn):
    termo = isbn
    resultados = [l for l in biblioteca if termo in l['titulo'].lower() or termo == l['isbn']]
    
    if resultados:
        return resultados
    else:
        return []

def alterar_livro(isbn, form_dados):
    for livro in biblioteca:
        if livro['isbn'] == isbn:
            livro['titulo'] = form_dados['titulo']
            livro['autor'] = form_dados['autor']
            livro['genero'] = form_dados['genero']
            livro['editora'] = form_dados['editora']
            livro['paginas'] = int(form_dados['paginas'])
            livro['localizacao'] = form_dados['localizacao']
            dados.salvar_no_arquivo(biblioteca)
            return "✔ Atualizado!"
    return "❌ Livro não encontrado."