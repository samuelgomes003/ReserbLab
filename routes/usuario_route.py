from flask import Blueprint
usuario_bp = Blueprint('usuarios', __name__)

@usuario_bp.get('/')
def listar():
    return {"msg": "listar usuários"}
