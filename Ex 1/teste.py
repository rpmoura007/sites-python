from flask import Flask, jsonify

app = Flask(__name__)

# Lista de Fruta
lista_de_frutas = [
    'Kiwi',
    'Pitaya',
    'Fruta do Conde',
    'Atemoia',
    'Toranja'
]


# Links 
@app.route('/')
def home():
    return 'Miha primeira API! Acesse> /frutas'

@app.route('/frutas')
def get_frutas():
    return jsonify(lista_de_frutas)

if __name__ == '__main__':
    app.run(debug=True)
