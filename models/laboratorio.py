from extensions.database import db

class Laboratorio(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), unique=True, nullable=False)
    capacidade = db.Column(db.Integer, nullable=False)
