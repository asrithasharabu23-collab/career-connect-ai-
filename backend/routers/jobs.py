
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db, Job, Application

jobs_bp = Blueprint("jobs", __name__)


@jobs_bp.route("/", methods=["GET"])
def get_jobs():

    search = request.args.get("search", "").strip()

    query = Job.query

    if search:
        query = query.filter(
            db.or_(
                Job.title.ilike(f"%{search}%"),
                Job.company.ilike(f"%{search}%"),
                Job.location.ilike(f"%{search}%")
            )
        )

    jobs = query.order_by(Job.created_at.desc()).all()

    return jsonify([{
        "id": job.id,
        "title": job.title,
        "company": job.company,
        "location": job.location,
        "description": job.description,
        "required_skills": job.required_skills,
        "job_type": job.job_type,
        "apply_url": job.apply_url
    } for job in jobs])


@jobs_bp.route("/<int:job_id>", methods=["GET"])
def job_details(job_id):

    job = Job.query.get_or_404(job_id)

    return jsonify({
        "id": job.id,
        "title": job.title,
        "company": job.company,
        "location": job.location,
        "description": job.description,
        "required_skills": job.required_skills,
        "job_type": job.job_type,
        "apply_url": job.apply_url
    })


@jobs_bp.route("/<int:job_id>/apply", methods=["POST"])
@jwt_required()
def apply_job(job_id):

    user_id = int(get_jwt_identity())

    job = Job.query.get(job_id)

    if not job:
        return jsonify({"message": "Job not found"}), 404

    existing = Application.query.filter_by(
        user_id=user_id,
        job_id=job_id
    ).first()

    if existing:
        return jsonify({"message": "Already applied"}), 409

    application = Application(
        user_id=user_id,
        job_id=job_id
    )

    db.session.add(application)
    db.session.commit()

    return jsonify({
        "message": "Job application submitted successfully"
    }), 201


@jobs_bp.route("/my-applications", methods=["GET"])
@jwt_required()
def my_applications():

    user_id = int(get_jwt_identity())

    applications = Application.query.filter_by(
        user_id=user_id
    ).all()

    return jsonify([{
        "application_id": app.id,
        "job_id": app.job_id,
        "job_title": app.job.title,
        "company": app.job.company,
        "status": app.status,
        "applied_at": app.applied_at.isoformat()
    } for app in applications])
