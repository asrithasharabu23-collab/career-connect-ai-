
import os
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.utils import secure_filename

from database import db, Resume
from services.resume_service import extract_resume_text, validate_resume
from services.ai_service import generate_ai_response

resume_bp = Blueprint("resume", __name__)


@resume_bp.route("/analyze", methods=["POST"])
@jwt_required()
def analyze_resume():

    file = request.files.get("resume")

    if not validate_resume(file):
        return jsonify({
            "message": "Please upload a valid PDF resume"
        }), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"message": "Invalid filename"}), 400

    upload_folder = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_folder, exist_ok=True)

    user_id = get_jwt_identity()
    saved_filename = f"{user_id}_{filename}"
    file_path = os.path.join(upload_folder, saved_filename)

    file.save(file_path)

    try:
        resume_text = extract_resume_text(file_path)

        if not resume_text:
            return jsonify({"message": "No readable text found in PDF"}), 400

        prompt = f"""
        Analyze this resume for a job seeker.

        Resume:
        {resume_text[:12000]}

        Give:
        1. Resume strengths.
        2. Missing skills.
        3. ATS improvement suggestions.
        4. Suitable job roles.
        5. Overall improvement plan.
        """

        analysis = generate_ai_response(prompt)

        resume = Resume(
            user_id=int(user_id),
            filename=saved_filename,
            extracted_text=resume_text,
            analysis=analysis
        )

        db.session.add(resume)
        db.session.commit()

        return jsonify({
            "message": "Resume analyzed successfully",
            "analysis": analysis
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"message": str(e)}), 500
