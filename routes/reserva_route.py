from flask import Blueprint
reserva_bp = Blueprint('reservas', __name__)

@reserva_bp.get('/')
def listar():
    return {"msg": "listar reservas"}
