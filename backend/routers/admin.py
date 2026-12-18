
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db, User, Job, Application

admin_bp = Blueprint("admin", __name__)


def check_admin():
    user = User.query.get(int(get_jwt_identity()))
    return user if user and user.role == "admin" else None


@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():

    if not check_admin():
        return jsonify({"message": "Admin access required"}), 403

    return jsonify({
        "total_users": User.query.count(),
        "total_jobs": Job.query.count(),
        "total_applications": Application.query.count()
    })


@admin_bp.route("/jobs", methods=["POST"])
@jwt_required()
def add_job():

    if not check_admin():
        return jsonify({"message": "Admin access required"}), 403

    data = request.get_json() or {}

    required = ["title", "company"]

    if any(not data.get(field) for field in required):
        return jsonify({"message": "Job title and company are required"}), 400

    job = Job(
        title=data["title"],
        company=data["company"],
        location=data.get("location", ""),
        description=data.get("description", ""),
        required_skills=data.get("required_skills", ""),
        job_type=data.get("job_type", "Full-time"),
        apply_url=data.get("apply_url", "")
    )

    db.session.add(job)
    db.session.commit()

    return jsonify({"message": "Job added successfully"}), 201


@admin_bp.route("/jobs/<int:job_id>", methods=["DELETE"])
@jwt_required()
def delete_job(job_id):

    if not check_admin():
        return jsonify({"message": "Admin access required"}), 403

    job = Job.query.get(job_id)

    if not job:
        return jsonify({"message": "Job not found"}), 404

    db.session.delete(job)
    db.session.commit()

    return jsonify({"message": "Job deleted successfully"})
