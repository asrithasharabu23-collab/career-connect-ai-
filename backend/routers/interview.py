
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from services.ai_service import generate_interview_questions

interview_bp = Blueprint("interview", __name__)


@interview_bp.route("/questions", methods=["POST"])
@jwt_required()
def interview_questions():

    data = request.get_json() or {}

    role = data.get("role", "")
    level = data.get("level", "Beginner")

    if not role:
        return jsonify({
            "message": "Please enter a job role"
        }), 400

    questions = generate_interview_questions(role, level)

    return jsonify({
        "role": role,
        "level": level,
        "questions": questions
    })
