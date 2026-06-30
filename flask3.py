from flask import Flask, request, jsonify, render_template  # ← render_template
import functions as F
import dados                                                 # ← importa dados

app = Flask(__name__)

@app.route("/")
def home():
    biblioteca = dados.carregar_do_arquivo()
    return render_template("index.html", livros=biblioteca)  # ← renderiza o HTML

@app.route("/livros", methods=['GET', 'POST'])
def livros():
    if request.method == 'GET':
        return F.listar()
    if request.method == 'POST':
        return F.cadastrar()

@app.route("/livros/<isbn>", methods=['GET', 'PUT'])
def livro(isbn):
    if request.method == 'GET':
        return F.pesquisar(isbn)
    if request.method == 'PUT':
        return F.alterar_livro(isbn)

if __name__ == '__main__':
    app.run(debug=True)