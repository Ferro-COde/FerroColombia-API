from firebase_functions import https_fn
import firebase_admin

# Inicialización mínima
if not firebase_admin._apps:
    firebase_admin.initialize_app()

@https_fn.on_request()
def api_ferro(req: https_fn.Request) -> https_fn.Response:
    # IMPORTANTE: Cargamos Flask y Pydantic solo cuando alguien entra a la URL
    from flask import Flask, request, jsonify
    from database import get_db
    from schemas import GameSessionPayload, LevelLogCreate
    from pydantic import ValidationError

    app = Flask(__name__)
    db = get_db()

    @app.route('/session', methods=['POST'])
    def save_session():
        try:
            payload = GameSessionPayload(**request.json)
            doc_ref = db.collection('game_sessions').document()
            doc_ref.set(payload.dict())
            return jsonify({"status": "exito", "id": doc_ref.id}), 200
        except ValidationError as e:
            return jsonify({"error": "Datos invalidos", "detalles": e.errors()}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route('/log', methods=['POST'])
    def save_log():
        try:
            payload = LevelLogCreate(**request.json)
            db.collection('level_logs').add(payload.dict())
            return jsonify({"status": "log_guardado"}), 200
        except ValidationError as e:
            return jsonify({"error": "Esquema invalido"}), 400

    # Ejecutar la lógica de Flask
    with app.request_context(req.environ):
        return app.full_dispatch_request()