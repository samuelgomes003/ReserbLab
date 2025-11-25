from flask import Blueprint
laboratorio_bp = Blueprint('laboratorios', __name__)

@laboratorio_bp.get('/')
def listar():
    return {"msg": "listar laboratórios"}
