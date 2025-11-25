from extensions.database import db

class Reserva(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    laboratorio_id = db.Column(db.Integer, nullable=False)
    usuario_id = db.Column(db.Integer, nullable=False)
    horario = db.Column(db.String(50), nullable=False)
