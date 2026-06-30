from flask import Flask, request, jsonify , render_template
import functions as F

app = Flask(__name__)

@app.route('/')
def home():
    return "Página inicial da API"

@app.route("/livros/forms" , methods=['GET'])
def form():
    return render_template('form.html')

@app.route("/livros" , methods=['POST', 'GET'])
def livros():
    if request.method == 'GET':
        return F.listar()
    if request.method == 'POST':
        dados = request.form
        return F.cadastrar(dados)

@app.route("/livros/<isbn>", methods=["GET"])
def pesquisar(isbn):
    return F.pesquisar(isbn)


@app.route("/livros/<isbn>", methods=["PUT"])
def alterar_livro(isbn):
    return F.alterar_livro(isbn)

# atualizar - update 

@app.route("/livros/<isbn>/editar" , methods=["GET" , "POST"])
def atualizar(isbn):
    if request.method == "GET":
        livro= F.pesquisar(isbn)
        return render_template('form.html' , livro=livro)
    if request.method == "POST":
        dados = request.form
        return F.alterar_livro(isbn, dados)    



if __name__ == "__main__":
    app.run(debug=True)
