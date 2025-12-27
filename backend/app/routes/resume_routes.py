from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os
from app.models import Resume, SessionLocal
from app.parsers.resume_parser import ResumeParser
from app.ats.ats_scorer import ATSScorer
from app.config import Config

bp = Blueprint('resumes', __name__, url_prefix='/api')
parser = ResumeParser()
ats_scorer = ATSScorer()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

@bp.route('/upload-resume', methods=['POST'])
def upload_resume():
    """Upload and parse a resume"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type'}), 400
    
    try:
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        # Parse resume
        parsed_data = parser.parse_file(filepath)
        
        # Calculate ATS score
        ats_scores = ats_scorer.calculate_ats_score(parsed_data)
        
        # Save to database
        db = SessionLocal()
        resume = Resume(
            filename=filename,
            candidate_name=parsed_data['candidate_name'],
            email=parsed_data['email'],
            phone=parsed_data['phone'],
            skills=parsed_data['skills'],
            experience=parsed_data['experience'],
            education=parsed_data['education'],
            certifications=parsed_data['certifications'],
            raw_text=parsed_data['raw_text'],
            years_of_experience=parsed_data['years_of_experience'],
            highest_degree=parsed_data['highest_degree']
        )
        
        db.add(resume)
        db.commit()
        db.refresh(resume)
        
        result = resume.to_dict()
        result['ats_scores'] = ats_scores
        db.close()
        
        return jsonify({
            'message': 'Resume uploaded and parsed successfully',
            'resume': result
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/resumes', methods=['GET'])
def get_resumes():
    """Get all resumes"""
    try:
        db = SessionLocal()
        resumes = db.query(Resume).all()
        result = [resume.to_dict() for resume in resumes]
        db.close()
        
        return jsonify({
            'count': len(result),
            'resumes': result
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/resumes/<int:resume_id>', methods=['GET'])
def get_resume(resume_id):
    """Get a specific resume"""
    try:
        db = SessionLocal()
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        db.close()
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        return jsonify(resume.to_dict()), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/resumes/<int:resume_id>/ats-score', methods=['GET'])
def get_ats_score(resume_id):
    """Get ATS score for a resume"""
    try:
        db = SessionLocal()
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        
        if not resume:
            db.close()
            return jsonify({'error': 'Resume not found'}), 404
        
        # Calculate ATS score
        ats_scores = ats_scorer.calculate_ats_score(resume.to_dict())
        
        db.close()
        
        return jsonify({
            'resume_id': resume_id,
            'candidate_name': resume.candidate_name,
            'ats_scores': ats_scores
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/resumes/<int:resume_id>', methods=['DELETE'])
def delete_resume(resume_id):
    """Delete a resume"""
    try:
        db = SessionLocal()
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        
        if not resume:
            db.close()
            return jsonify({'error': 'Resume not found'}), 404
        
        # Delete file
        filepath = os.path.join(Config.UPLOAD_FOLDER, resume.filename)
        if os.path.exists(filepath):
            os.remove(filepath)
        
        db.delete(resume)
        db.commit()
        db.close()
        
        return jsonify({'message': 'Resume deleted successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500