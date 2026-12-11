from flask import Blueprint, request
from utils.response import success_response, error_response
from utils.validation import validate_required_fields
from services.groq_service import generate_summary_with_groq

summary_bp = Blueprint("summary", __name__)

@summary_bp.route("/api/summary/generate", methods=["POST"])
def generate_summary():
    data = request.get_json() or {}
    err = validate_required_fields(data, ["text"])
    if err:
        return error_response(err), 400
    try:
        result = generate_summary_with_groq(data["text"])
        return success_response({"summary": result}, "Summary generated"), 200
    except Exception as e:
        return error_response(str(e)), 500