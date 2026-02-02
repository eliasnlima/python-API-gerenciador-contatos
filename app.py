from flask import Flask, jsonify, request

app = Flask(__name__)

contatos = [
    {   
        'nome' : "joao",
        'numero' : 11968370924
    },
    {   
        'nome' : "diego",
        'numero' : 11976543678
    },
     {   
        'nome' : "ana",
        'numero' : 11976543289
    },
]

@app.route('/contatos', methods=['GET'])
def lista_contatos():
    return jsonify(contatos)

@app.route('/contatos/<string:nome>', methods=['GET'])
def contato_nome(nome):
    for contato in contatos:
        if contato.get('nome') == nome:
            return jsonify(contato)
        
    return jsonify({"erro": "Contato não encontrado"}), 404

@app.route('/contatos/<string:nome>', methods=['PUT'])
def edit_contato(nome):
    contato_edit = request.get_json()
    for indice, contato in enumerate(contatos):
        if contato.get('nome') == nome:
            contatos[indice].update(contato_edit)
            return jsonify(contatos)
        
    return jsonify({"erro": "Contato não encontrado"}), 404

@app.route('/contatos', methods=['POST'])
def add_contato():
    novo = request.get_json()
    contatos.append(novo)

    return jsonify(contatos)

@app.route('/contatos/<string:nome>', methods=['DELETE'])
def delete_contato(nome):
    for indice, contato in enumerate(contatos):
        if contato.get('nome') == nome:
            del contatos[indice]
            return jsonify(contatos)
    
    return jsonify({"erro": "Contato não encontrado"}), 404


app.run(port=5100,host='localhost', debug=True)