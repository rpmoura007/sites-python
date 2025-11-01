from flask import Flask, jsonify

app = Flask(__name__)

lista_de_filmes = [ 
    'Sabrina',
    'The Dirt',
    'Metal Lords',
    'Tropa de Elite',
    'A voz do silêncio',
    'Star Wars',
    'O Senhor dos Anéis'
]

@app.route('/')
def home():
    return 'Miha segunda API! Acesse> /filmes'

@app.route('/filmes')
def get_filmes():
    return jsonify(lista_de_filmes)

if __name__ == '__main__':
    app.run(debug=True)