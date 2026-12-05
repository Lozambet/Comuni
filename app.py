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
        self.densità = round(int(popolazione)/float(superficie)) if popolazione is not None and superficie else 0
        # +'ab/km²'
        self.superficie = round(superficie, 0) if superficie else 0
        self.regione = regione
    def __str__(self):
        return f"{self.nome}, {self.popolazione} abitanti"
    def to_dict(self):
        return {
            "nome": self.nome,
            "sigla": self.sigla,
            "popolazione": self.popolazione,
            "superficie": self.superficie,
            "regione": self.regione,
            "densità": self.densità,
        }


for el in dizionario:
    lista_comuni.append(comune(
        el['nome'],
        el['sigla'],
        el['popolazione'],
        el['superficie'],
        el['regione'],
        ))

print(lista_comuni[0].densità)

ordinati = sorted(lista_comuni, key=lambda x:x.popolazione, reverse=True)

@app.route('/api/alfabetico')
def send_v1():
    return jsonify(dizionario)

@app.route('/api/abitanti')
def send_v2():
    return jsonify([c.to_dict() for c in ordinati])

if __name__=='__main__':
    app.run(debug=True)