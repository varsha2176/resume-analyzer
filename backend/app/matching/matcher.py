import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.config import Config

class ResumeMatcher:
    """Match resumes to job descriptions and calculate scores"""
    
    def __init__(self):
        """Initialize matcher with configuration"""
        self.skill_weight = Config.SKILL_WEIGHT
        self.experience_weight = Config.EXPERIENCE_WEIGHT
        self.education_weight = Config.EDUCATION_WEIGHT
        self.keyword_weight = Config.KEYWORD_WEIGHT
        
        self.vectorizer = TfidfVectorizer(
            max_features=500,
            stop_words='english',
            ngram_range=(1, 2)
        )
    
    def calculate_match(self, resume_data, job_data):
        """Calculate overall match score between resume and job"""
        
        # Calculate individual scores
        skill_score = self._calculate_skill_match(resume_data, job_data)
        experience_score = self._calculate_experience_match(resume_data, job_data)
        education_score = self._calculate_education_match(resume_data, job_data)
        keyword_score = self._calculate_keyword_match(resume_data, job_data)
        
        # Calculate weighted overall score
        overall_score = (
            skill_score * self.skill_weight +
            experience_score * self.experience_weight +
            education_score * self.education_weight +
            keyword_score * self.keyword_weight
        )
        
        # Get skill gap analysis
        matched_skills, missing_skills = self._analyze_skill_gap(resume_data, job_data)
        
        return {
            'overall_score': overall_score,
            'skill_score': skill_score,
            'experience_score': experience_score,
            'education_score': education_score,
            'keyword_score': keyword_score,
            'matched_skills': matched_skills,
            'missing_skills': missing_skills,
            'skill_gap': self._calculate_skill_gap_percentage(matched_skills, missing_skills)
        }
    
    def _calculate_skill_match(self, resume_data, job_data):
        """Calculate skill match score"""
        resume_skills = set(
            skill['skill'].lower() 
            for skill in (resume_data.get('skills') or [])
        )
        
        required_skills = set(
            skill.lower() 
            for skill in (job_data.get('required_skills') or [])
        )
        
        preferred_skills = set(
            skill.lower() 
            for skill in (job_data.get('preferred_skills') or [])
        )
        
        if not required_skills:
            return 0.0
        
        # Calculate matches
        required_matches = len(resume_skills & required_skills)
        preferred_matches = len(resume_skills & preferred_skills)
        
        # Required skills are weighted more heavily
        required_score = (required_matches / len(required_skills)) * 100
        preferred_score = (preferred_matches / max(len(preferred_skills), 1)) * 100 if preferred_skills else 0
        
        # Combined score (70% required, 30% preferred)
        return required_score * 0.7 + preferred_score * 0.3
    
    def _calculate_experience_match(self, resume_data, job_data):
        """Calculate experience match score"""
        resume_exp = resume_data.get('years_of_experience', 0)
        required_exp = job_data.get('required_experience', 0)
        
        if required_exp == 0:
            return 100.0
        
        if resume_exp >= required_exp:
            # Has required experience or more
            return 100.0
        elif resume_exp >= required_exp * 0.7:
            # Has 70%+ of required experience
            return (resume_exp / required_exp) * 100
        else:
            # Less than 70% of required experience
            return (resume_exp / required_exp) * 70
    
    def _calculate_education_match(self, resume_data, job_data):
        """Calculate education match score"""
        education_hierarchy = {
            'PhD': 4,
            'Masters': 3,
            'Bachelors': 2,
            'Not specified': 1
        }
        
        resume_edu = resume_data.get('highest_degree', 'Not specified')
        required_edu = job_data.get('required_education', 'Not specified')
        
        resume_level = education_hierarchy.get(resume_edu, 1)
        required_level = education_hierarchy.get(required_edu, 1)
        
        if resume_level >= required_level:
            return 100.0
        elif resume_level == required_level - 1:
            return 70.0
        else:
            return 40.0
    
    def _calculate_keyword_match(self, resume_data, job_data):
        """Calculate keyword match using TF-IDF and cosine similarity"""
        resume_text = resume_data.get('raw_text', '')
        job_text = job_data.get('description', '')
        
        if not resume_text or not job_text:
            return 0.0
        
        try:
            # Create TF-IDF vectors
            tfidf_matrix = self.vectorizer.fit_transform([resume_text, job_text])
            
            # Calculate cosine similarity
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            
            return similarity * 100
        except:
            return 0.0
    
    def _analyze_skill_gap(self, resume_data, job_data):
        """Analyze skill gap between resume and job requirements"""
        resume_skills = set(
            skill['skill'].lower() 
            for skill in (resume_data.get('skills') or [])
        )
        
        required_skills = set(
            skill.lower() 
            for skill in (job_data.get('required_skills') or [])
        )
        
        matched_skills = list(resume_skills & required_skills)
        missing_skills = list(required_skills - resume_skills)
        
        return matched_skills, missing_skills
    
    def _calculate_skill_gap_percentage(self, matched_skills, missing_skills):
        """Calculate skill gap as percentage"""
        total_required = len(matched_skills) + len(missing_skills)
        
        if total_required == 0:
            return {
                'matched_percentage': 0,
                'gap_percentage': 0,
                'total_required': 0
            }
        
        matched_percentage = (len(matched_skills) / total_required) * 100
        gap_percentage = (len(missing_skills) / total_required) * 100
        
        return {
            'matched_percentage': round(matched_percentage, 2),
            'gap_percentage': round(gap_percentage, 2),
            'total_required': total_required,
            'matched_count': len(matched_skills),
            'missing_count': len(missing_skills)
        }
    
    def rank_candidates(self, resume_list, job_data):
        """Rank multiple candidates for a job"""
        matches = []
        
        for resume in resume_list:
            match_result = self.calculate_match(resume, job_data)
            match_result['resume_id'] = resume.get('id')
            match_result['candidate_name'] = resume.get('candidate_name', 'Unknown')
            matches.append(match_result)
        
        # Sort by overall score descending
        matches.sort(key=lambda x: x['overall_score'], reverse=True)
        
        return matches[:Config.TOP_CANDIDATES]