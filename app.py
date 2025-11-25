from flask import Flask
from config import Config
from extensions.database import db
from routes.laboratorio_routes import laboratorio_bp
from routes.reserva_routes import reserva_bp
from routes.usuario_routes import usuario_bp

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

app.register_blueprint(laboratorio_bp, url_prefix='/laboratorios')
app.register_blueprint(reserva_bp, url_prefix='/reservas')
app.register_blueprint(usuario_bp, url_prefix='/usuarios')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
