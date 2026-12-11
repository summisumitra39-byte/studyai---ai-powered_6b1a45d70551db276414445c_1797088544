from flask import Blueprint, request
from utils.response import success_response, error_response
from utils.validation import validate_required_fields
from services.groq_service import generate_quiz_with_groq
from services.firebase_service import save_data

quiz_bp = Blueprint("quiz", __name__)

@quiz_bp.route("/api/quiz/generate", methods=["POST"])
def generate_quiz():
    data = request.get_json() or {}
    err = validate_required_fields(data, ["topic"])
    if err:
        return error_response(err, "VALIDATION_ERROR"), 400

    topic = data["topic"]
    num = data.get("num_questions", 5)
    try:
        result = generate_quiz_with_groq(topic, num)
        doc_id = save_data("quizzes", {"topic": topic, "result": result})
        return success_response({"id": doc_id, "topic": topic, "quiz": result}, "Quiz generated"), 200
    except Exception as e:
        return error_response(str(e)), 500