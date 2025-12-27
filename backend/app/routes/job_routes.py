from flask import Blueprint, request, jsonify
from app.models import Job, Resume, SessionLocal
from datetime import datetime

bp = Blueprint('jobs', __name__, url_prefix='/api')

@bp.route('/create-job', methods=['POST'])
def create_job():
    """Create a new job posting"""
    db = SessionLocal()
    try:
        data = request.get_json()
        
        if not data or 'title' not in data or 'description' not in data:
            return jsonify({'error': 'Title and description are required'}), 400
        
        # Parse skills from the explicit_skills field
        required_skills = []
        if data.get('explicit_skills'):
            skills_text = data['explicit_skills'].strip()
            # Split by newlines or commas
            skills_list = [s.strip() for s in skills_text.replace(',', '\n').split('\n') if s.strip()]
            required_skills = skills_list
        
        # Create job
        job = Job(
            title=data['title'],
            company=data.get('company', ''),
            location=data.get('location', ''),
            description=data['description'],
            required_skills=required_skills,
            preferred_skills=[],
            required_experience=data.get('required_experience', 0),
            required_education=data.get('required_education', ''),
            responsibilities=[]
        )
        
        db.add(job)
        db.commit()
        db.refresh(job)
        
        result = job.to_dict()
        db.close()
        
        return jsonify({
            'message': 'Job created successfully',
            'job': result
        }), 201
        
    except Exception as e:
        db.close()
        return jsonify({'error': f'Failed to create job: {str(e)}'}), 500

@bp.route('/jobs', methods=['GET'])
def get_jobs():
    """Get all job postings"""
    db = SessionLocal()
    try:
        jobs = db.query(Job).all()
        result = [job.to_dict() for job in jobs]
        db.close()
        
        return jsonify({
            'jobs': result,
            'count': len(result)
        }), 200
    except Exception as e:
        db.close()
        return jsonify({'error': str(e)}), 500

@bp.route('/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    """Get a specific job by ID"""
    db = SessionLocal()
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        
        if not job:
            db.close()
            return jsonify({'error': 'Job not found'}), 404
        
        result = job.to_dict()
        db.close()
        return jsonify(result), 200
    except Exception as e:
        db.close()
        return jsonify({'error': str(e)}), 500

@bp.route('/jobs/<int:job_id>', methods=['DELETE'])
def delete_job(job_id):
    """Delete a job posting"""
    db = SessionLocal()
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        
        if not job:
            db.close()
            return jsonify({'error': 'Job not found'}), 404
        
        db.delete(job)
        db.commit()
        db.close()
        
        return jsonify({'message': 'Job deleted successfully'}), 200
    except Exception as e:
        db.close()
        return jsonify({'error': str(e)}), 500

@bp.route('/match/<int:resume_id>/<int:job_id>', methods=['GET'])
def match_resume_to_job(resume_id, job_id):
    """Match a specific resume to a specific job"""
    db = SessionLocal()
    try:
        resume = db.query(Resume).filter(Resume.id == resume_id).first()
        job = db.query(Job).filter(Job.id == job_id).first()
        
        if not resume:
            db.close()
            return jsonify({'error': 'Resume not found'}), 404
        
        if not job:
            db.close()
            return jsonify({'error': 'Job not found'}), 404
        
        # Calculate match score
        match_result = calculate_match_score(resume, job)
        db.close()
        
        return jsonify(match_result), 200
    except Exception as e:
        db.close()
        return jsonify({'error': str(e)}), 500

@bp.route('/candidates/<int:job_id>', methods=['GET'])
def get_ranked_candidates(job_id):
    """Get all candidates ranked by match score for a specific job"""
    db = SessionLocal()
    try:
        job = db.query(Job).filter(Job.id == job_id).first()
        
        if not job:
            db.close()
            return jsonify({'error': 'Job not found'}), 404
        
        resumes = db.query(Resume).all()
        
        if not resumes:
            db.close()
            return jsonify({
                'job': job.to_dict(),
                'candidates': [],
                'message': 'No resumes found'
            }), 200
        
        # Calculate match scores for all resumes
        candidates = []
        for resume in resumes:
            match_result = calculate_match_score(resume, job)
            candidates.append({
                'resume_id': resume.id,
                'candidate_name': resume.candidate_name,
                'email': resume.email,
                'phone': resume.phone,
                'years_of_experience': resume.years_of_experience,
                'highest_degree': resume.highest_degree,
                'skills': resume.skills,
                'match_score': match_result['overall_score'],
                'scores': match_result['scores'],
                'matched_skills': match_result['matched_skills'],
                'missing_skills': match_result['missing_skills'],
                'skill_gap_percentage': match_result.get('skill_gap_percentage', 0)
            })
        
        # Sort by match score (descending)
        candidates.sort(key=lambda x: x['match_score'], reverse=True)
        
        # Add ranking
        for i, candidate in enumerate(candidates, 1):
            candidate['rank'] = i
        
        db.close()
        
        return jsonify({
            'job': job.to_dict(),
            'candidates': candidates,
            'total_candidates': len(candidates)
        }), 200
        
    except Exception as e:
        db.close()
        return jsonify({'error': str(e)}), 500

@bp.route('/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    """Get statistics for dashboard"""
    db = SessionLocal()
    try:
        total_resumes = db.query(Resume).count()
        total_jobs = db.query(Job).count()
        
        # Calculate average match scores if there are both resumes and jobs
        avg_match_score = 0
        if total_resumes > 0 and total_jobs > 0:
            total_score = 0
            count = 0
            for job in db.query(Job).all():
                for resume in db.query(Resume).all():
                    match_result = calculate_match_score(resume, job)
                    total_score += match_result['overall_score']
                    count += 1
            avg_match_score = total_score / count if count > 0 else 0
        
        db.close()
        
        return jsonify({
            'total_resumes': total_resumes,
            'total_jobs': total_jobs,
            'avg_match_score': round(avg_match_score, 2),
            'recent_uploads': total_resumes
        }), 200
    except Exception as e:
        db.close()
        return jsonify({'error': str(e)}), 500


def calculate_match_score(resume, job):
    """Calculate match score between resume and job"""
    
    # Get skills
    resume_skills = set([s.lower() for s in (resume.skills or [])])
    job_skills = set([s.lower() for s in (job.required_skills or [])])
    
    # Skill matching
    if job_skills:
        matched_skills = list(resume_skills.intersection(job_skills))
        missing_skills = list(job_skills - resume_skills)
        skill_score = (len(matched_skills) / len(job_skills)) * 100 if job_skills else 0
    else:
        matched_skills = []
        missing_skills = []
        skill_score = 100
    
    # Experience matching
    resume_exp = resume.years_of_experience or 0
    required_exp = job.required_experience or 0
    
    if required_exp == 0:
        experience_score = 100
    elif resume_exp >= required_exp:
        experience_score = 100
    else:
        experience_score = (resume_exp / required_exp) * 100
    
    # Education matching (simplified)
    education_score = 80 if resume.highest_degree else 50
    
    # Overall score (weighted average)
    overall_score = (skill_score * 0.5) + (experience_score * 0.3) + (education_score * 0.2)
    
    return {
        'overall_score': round(overall_score, 2),
        'scores': {
            'skill_score': round(skill_score, 2),
            'experience_score': round(experience_score, 2),
            'education_score': round(education_score, 2)
        },
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'skill_gap_percentage': round((len(missing_skills) / len(job_skills) * 100) if job_skills else 0, 2)
    }