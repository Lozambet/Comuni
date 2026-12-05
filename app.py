import json
from flask import Flask, request, jsonify
from flask_cors import CORS

lista_comuni=[]
app = Flask(__name__)
CORS(app)

with open ('comuni.json', 'r') as f:
    dizionario=json.load(f)

class comune:
    def __init__(self, nome, sigla, popolazione, superficie, regione):
        self.nome = nome
        self.sigla = sigla
        self.popolazione = popolazione
        self.superficie = superficie
        self.regione = regione
    def __str__(self):
        return f"{self.nome}, {self.popolazione} abitanti"

for ind, el in enumerate(dizionario):
    lista_comuni.append(comune(
        el['nome'],
        el['sigla'],
        el['popolazione'],
        el['superficie'],
        el['regione'],
        ))

ordinati = sorted(lista_comuni, key=lambda x:x.popolazione, reverse=True)

@app.route('/api/alfabetico')
def send():
    return jsonify(dizionario)

if __name__=='__main__':
    app.run(debug=True)