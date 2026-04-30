from flask import Flask, send_from_directory
from flask_cors import CORS
from app.extensions import Base, engine
# Pastikan baris ini ada agar tabel 'opener_requests' terdaftar
import app.models.opener 
from app.routes.opener_routes import opener_bp

def create_app():
    app = Flask(__name__, static_folder="../static", static_url_path="")
    CORS(app)
    
    # Perintah untuk membuat tabel di data.db
    Base.metadata.create_all(bind=engine)
    
    app.register_blueprint(opener_bp)

    @app.route("/")
    def index():
        return send_from_directory(app.static_folder, "index.html")

    return app