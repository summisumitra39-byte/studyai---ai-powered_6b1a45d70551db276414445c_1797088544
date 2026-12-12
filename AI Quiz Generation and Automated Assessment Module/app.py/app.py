import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

from routes.quiz import quiz_bp
from routes.flashcard import flashcard_bp
from routes.summary import summary_bp

app.register_blueprint(quiz_bp)
app.register_blueprint(flashcard_bp)
app.register_blueprint(summary_bp)

@app.route("/", methods=["GET"])
def health():
    return {"success": True, "message": "StudyAI Backend Running"}

@app.route("/api/health", methods=["GET"])
def api_health():
    return {"success": True, "message": "OK"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)