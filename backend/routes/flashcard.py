from flask import Blueprint, request
from utils.response import success_response, error_response
from utils.validation import validate_required_fields
from services.groq_service import generate_flashcards_with_groq
from services.firebase_service import save_data

flashcard_bp = Blueprint("flashcard", __name__)

@flashcard_bp.route("/api/flashcards/generate", methods=["POST"])
def generate_flashcards():
    data = request.get_json() or {}
    err = validate_required_fields(data, ["topic"])
    if err:
        return error_response(err), 400
    try:
        result = generate_flashcards_with_groq(data["topic"], data.get("count", 10))
        doc_id = save_data("flashcards", {"topic": data["topic"], "result": result})
        return success_response({"id": doc_id, "flashcards": result}, "Flashcards generated"), 200
    except Exception as e:
        return error_response(str(e)), 500