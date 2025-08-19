from flask import Flask, request, jsonify

app = Flask(__name__)

usuarios = []
id_atual = 1 

@app.route('/usuarios', methods=['POST'])
def criar_usuario():
    global id_atual

    data = request.json
    if not data or 'nome' not in data or 'email' not in data:
        return jsonify({"error": "Campos 'nome' e 'email' são obrigatórios"}), 400

    novo_usuario = {
        "id": id_atual,
        "nome": data['nome'],
        "email": data['email']
    }
    usuarios.append(novo_usuario)
    id_atual += 1

    return jsonify(novo_usuario), 201

@app.route('/usuarios', methods=['GET'])
def get_usuarios():
    return jsonify(usuarios), 200






if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)