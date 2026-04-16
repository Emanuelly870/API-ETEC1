from flask import Flask, jsonify, request

app = Flask(__name__)

livros = [
    {"id": 1, "titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899},
    {"id": 2, "titulo": "Memórias Póstumas de Brás Cubas", "autor": "Machado de Assis", "ano": 1881},
    {"id": 3, "titulo": "O Cortiço", "autor": "Aluísio Azevedo", "ano": 1890},
    {"id": 4, "titulo": "Capitães da Areia", "autor": "Jorge Amado", "ano": 1937}
]

@app.route('/livros', methods=['GET'])
def listar_livros():
    return jsonify(livros)

@app.route('/livros', methods=['POST'])
def criar_livro():
    dados = request.json

   
    if not dados.get('titulo') or not dados.get('autor'):
        return {"erro": "Título e autor são obrigatórios"}, 400

    if 'ano' in dados and dados['ano'] < 0:
        return {"erro": "Ano inválido"}, 400

    for l in livros:
        if l['titulo'].lower() == dados['titulo'].lower():
            return {"erro": "Livro já cadastrado"}, 400

    novo_livro = {
        "id": len(livros) + 1,
        "titulo": dados['titulo'],
        "autor": dados['autor'],
        "ano": dados.get('ano')
    }

    livros.append(novo_livro)

    return {
        "mensagem": "Livro cadastrado com sucesso",
        "livro": novo_livro
    }, 201


@app.route('/livros/<int:id>', methods=['PUT'])
def atualizar_livro(id):
    dados = request.json

    for livro in livros:
        if livro['id'] == id:

            if 'titulo' in dados and not dados['titulo']:
                return {"erro": "Título não pode ser vazio"}, 400

            if 'autor' in dados and not dados['autor']:
                return {"erro": "Autor não pode ser vazio"}, 400

            if 'ano' in dados and dados['ano'] < 0:
                return {"erro": "Ano inválido"}, 400

            if 'titulo' in dados:
                for l in livros:
                    if l['titulo'].lower() == dados['titulo'].lower() and l['id'] != id:
                        return {"erro": "Livro já cadastrado"}, 400

            livro['titulo'] = dados.get('titulo', livro['titulo'])
            livro['autor'] = dados.get('autor', livro['autor'])
            livro['ano'] = dados.get('ano', livro['ano'])

            return {
                "mensagem": "Livro atualizado com sucesso",
                "livro": livro
            }

    return {"erro": "Livro não encontrado"}, 404


@app.route('/livros/<int:id>', methods=['DELETE'])
def deletar_livro(id):
    for livro in livros:
        if livro['id'] == id:
            livros.remove(livro)
            return {"mensagem": "Livro removido com sucesso"}

    return {"erro": "Livro não encontrado"}, 404


if __name__ == '__main__':
    app.run(debug=True)