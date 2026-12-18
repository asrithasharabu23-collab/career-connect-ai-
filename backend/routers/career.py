
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from services.ai_service import (
    analyze_skills,
    career_recommendation
)

career_bp = Blueprint("career", __name__)


@career_bp.route("/guidance", methods=["POST"])
@jwt_required()
def guidance():

    data = request.get_json() or {}

    skills = data.get("skills", "")
    interests = data.get("interests", "")

    if not skills or not interests:
        return jsonify({
            "message": "Skills and interests are required"
        }), 400

    result = career_recommendation(interests, skills)

    return jsonify({
        "recommendations": result
    })


@career_bp.route("/skill-gap", methods=["POST"])
@jwt_required()
def skill_gap():

    data = request.get_json() or {}

    skills = data.get("skills", "")

    if not skills:
        return jsonify({"message": "Enter your current skills"}), 400

    result = analyze_skills(skills)

    return jsonify({
        "skill_analysis": result
    })
