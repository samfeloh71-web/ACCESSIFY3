"""
API Layer - Member 3 Responsibility
Flask server exposing REST endpoints that call engine functions.
"""

from flask import Flask
from flask_cors import CORS
from routes import routes_bp

app = Flask(__name__)
CORS(app)
app.register_blueprint(routes_bp)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
