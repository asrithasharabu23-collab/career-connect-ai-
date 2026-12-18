
import os
from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config
from database import db

from routes.auth import auth_bp
from routes.profile import profile_bp
from routes.resume import resume_bp
from routes.jobs import jobs_bp
from routes.career import career_bp
from routes.interview import interview_bp
from routes.admin import admin_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(
    app,
    resources={
        r"/api/*": {
            "origins": [
                "http://localhost:5173",
                "http://127.0.0.1:5173",
                "http://localhost:5174",
                "http://127.0.0.1:5174"
            ]
        }
    },
    allow_headers=["Content-Type", "Authorization"],
    methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"]
)

db.init_app(app)
jwt = JWTManager(app)

# Register API routes
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(profile_bp, url_prefix="/api/profile")
app.register_blueprint(resume_bp, url_prefix="/api/resume")
app.register_blueprint(jobs_bp, url_prefix="/api/jobs")
app.register_blueprint(career_bp, url_prefix="/api/career")
app.register_blueprint(interview_bp, url_prefix="/api/interview")
app.register_blueprint(admin_bp, url_prefix="/api/admin")

@app.route("/")
def home():
    return jsonify({
        "message": "Career Connect AI API is running",
        "status": "success"
    })

@app.route("/api/health")
def health():
    try:
        db.session.execute(db.text("SELECT 1"))
        return jsonify({
            "status": "healthy",
            "database": "connected"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "database": "disconnected",
            "message": str(e)
        }), 500

if __name__ == "__main__":
    os.makedirs("uploads", exist_ok=True)

    with app.app_context():
        db.create_all()

    app.run(debug=True, port=5000)
