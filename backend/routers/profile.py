
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db, User, Profile

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/", methods=["GET"])
@jwt_required()
def get_profile():

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)
    profile = Profile.query.filter_by(user_id=user_id).first()

    if not user:
        return jsonify({"message": "User not found"}), 404

    return jsonify({
        "name": user.name,
        "email": user.email,
        "phone": profile.phone if profile else "",
        "education": profile.education if profile else "",
        "skills": profile.skills if profile else "",
        "interests": profile.interests if profile else "",
        "experience": profile.experience if profile else ""
    })


@profile_bp.route("/", methods=["PUT"])
@jwt_required()
def update_profile():

    user_id = int(get_jwt_identity())
    data = request.get_json() or {}

    user = User.query.get(user_id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    profile = Profile.query.filter_by(user_id=user_id).first()

    if not profile:
        profile = Profile(user_id=user_id)
        db.session.add(profile)

    user.name = data.get("name", user.name)

    profile.phone = data.get("phone", profile.phone)
    profile.education = data.get("education", profile.education)
    profile.skills = data.get("skills", profile.skills)
    profile.interests = data.get("interests", profile.interests)
    profile.experience = data.get("experience", profile.experience)

    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully"
    })
