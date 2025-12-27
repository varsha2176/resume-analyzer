from typing import Dict, List, Any
import re

class ATSScorer:
    """
    ATS (Applicant Tracking System) Scorer
    Evaluates resumes on multiple dimensions to provide an overall ATS compatibility score
    """
    
    def __init__(self):
        # Weights for different scoring components
        self.weights = {
            'content_quality': 0.25,
            'keyword_optimization': 0.30,
            'formatting': 0.20,
            'completeness': 0.15,
            'impact': 0.10
        }
        
        # Standard sections expected in a resume
        self.expected_sections = [
            'experience', 'education', 'skills', 'summary',
            'projects', 'certifications', 'achievements'
        ]
        
    def calculate_ats_score(self, resume_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate comprehensive ATS score for a resume
        
        Args:
            resume_data: Dictionary containing parsed resume information
            
        Returns:
            Dictionary with overall score and detailed breakdown
        """
        scores = {
            'content_quality': self._score_content_quality(resume_data),
            'keyword_optimization': self._score_keyword_optimization(resume_data),
            'formatting': self._score_formatting(resume_data),
            'completeness': self._score_completeness(resume_data),
            'impact': self._score_impact(resume_data)
        }
        
        # Calculate weighted overall score
        overall_score = sum(
            scores[component] * self.weights[component]
            for component in scores
        )
        
        # Generate suggestions
        suggestions = self._generate_suggestions(scores, resume_data)
        
        return {
            'overall_ats_score': round(overall_score, 2),
            'component_scores': {k: round(v, 2) for k, v in scores.items()},
            'suggestions': suggestions,
            'rating': self._get_rating(overall_score)
        }
    
    def _score_content_quality(self, resume_data: Dict[str, Any]) -> float:
        """Score the quality of resume content"""
        score = 0
        max_score = 100
        
        # Check work experience
        experience = resume_data.get('years_of_experience', 0)
        if experience > 0:
            score += min(30, experience * 3)  # Up to 30 points
        
        # Check skills count
        skills = resume_data.get('skills', [])
        if len(skills) >= 10:
            score += 30
        elif len(skills) >= 5:
            score += 20
        elif len(skills) > 0:
            score += 10
        
        # Check education
        education = resume_data.get('highest_degree', '').lower()
        if any(deg in education for deg in ['phd', 'doctorate']):
            score += 20
        elif any(deg in education for deg in ['master', 'mba', 'ms', 'ma']):
            score += 15
        elif any(deg in education for deg in ['bachelor', 'bs', 'ba', 'btech']):
            score += 10
        
        # Check certifications
        certifications = resume_data.get('certifications', [])
        score += min(20, len(certifications) * 5)  # Up to 20 points
        
        return min(score, max_score)
    
    def _score_keyword_optimization(self, resume_data: Dict[str, Any]) -> float:
        """Score keyword usage and optimization"""
        score = 0
        
        # Check skills diversity
        skills = resume_data.get('skills', [])
        if len(skills) >= 15:
            score += 40
        elif len(skills) >= 10:
            score += 30
        elif len(skills) >= 5:
            score += 20
        
        # Check for action verbs in description
        text = resume_data.get('raw_text', '').lower()
        action_verbs = [
            'achieved', 'improved', 'developed', 'managed', 'led',
            'created', 'implemented', 'designed', 'optimized', 'increased'
        ]
        found_verbs = sum(1 for verb in action_verbs if verb in text)
        score += min(30, found_verbs * 3)
        
        # Check for quantifiable achievements (numbers/percentages)
        numbers = re.findall(r'\d+%|\d+\+', text)
        score += min(30, len(numbers) * 3)
        
        return min(score, 100)
    
    def _score_formatting(self, resume_data: Dict[str, Any]) -> float:
        """Score resume formatting and structure"""
        score = 0
        
        # Check for contact information
        if resume_data.get('email'):
            score += 25
        if resume_data.get('phone'):
            score += 25
        
        # Check for clear sections
        text = resume_data.get('raw_text', '').lower()
        found_sections = sum(1 for section in self.expected_sections if section in text)
        score += min(50, found_sections * 10)
        
        return min(score, 100)
    
    def _score_completeness(self, resume_data: Dict[str, Any]) -> float:
        """Score resume completeness"""
        score = 0
        
        # Required fields
        if resume_data.get('candidate_name'):
            score += 20
        if resume_data.get('email'):
            score += 15
        if resume_data.get('phone'):
            score += 15
        if resume_data.get('years_of_experience', 0) > 0:
            score += 20
        if resume_data.get('highest_degree'):
            score += 15
        if len(resume_data.get('skills', [])) > 0:
            score += 15
        
        return min(score, 100)
    
    def _score_impact(self, resume_data: Dict[str, Any]) -> float:
        """Score the impact and achievements in resume"""
        score = 50  # Base score
        
        text = resume_data.get('raw_text', '').lower()
        
        # Look for achievement indicators
        achievement_keywords = [
            'increased', 'decreased', 'improved', 'reduced',
            'achieved', 'exceeded', 'awarded', 'recognized'
        ]
        found_achievements = sum(1 for keyword in achievement_keywords if keyword in text)
        score += min(30, found_achievements * 5)
        
        # Check for metrics
        metrics = re.findall(r'\d+%', text)
        score += min(20, len(metrics) * 4)
        
        return min(score, 100)
    
    def _generate_suggestions(self, scores: Dict[str, float], resume_data: Dict[str, Any]) -> List[Dict[str, str]]:
        """Generate improvement suggestions based on scores"""
        suggestions = []
        
        # Content Quality suggestions
        if scores['content_quality'] < 70:
            skills_count = len(resume_data.get('skills', []))
            if skills_count < 10:
                suggestions.append({
                    'category': 'Content',
                    'priority': 'High',
                    'suggestion': f'Add more skills to your resume. You currently have {skills_count} skills listed. Aim for at least 10-15 relevant skills.',
                    'impact': '+15-20 points'
                })
            
            if not resume_data.get('certifications') or len(resume_data.get('certifications', [])) == 0:
                suggestions.append({
                    'category': 'Content',
                    'priority': 'Medium',
                    'suggestion': 'Add relevant certifications to strengthen your profile.',
                    'impact': '+10-15 points'
                })
        
        # Keyword Optimization suggestions
        if scores['keyword_optimization'] < 70:
            suggestions.append({
                'category': 'Keywords',
                'priority': 'High',
                'suggestion': 'Include more action verbs (achieved, improved, developed, managed, led) to describe your accomplishments.',
                'impact': '+10-15 points'
            })
            
            suggestions.append({
                'category': 'Keywords',
                'priority': 'High',
                'suggestion': 'Add quantifiable achievements with numbers and percentages (e.g., "Increased sales by 30%").',
                'impact': '+15-20 points'
            })
        
        # Formatting suggestions
        if scores['formatting'] < 70:
            if not resume_data.get('email'):
                suggestions.append({
                    'category': 'Formatting',
                    'priority': 'High',
                    'suggestion': 'Add a professional email address to your contact information.',
                    'impact': '+25 points'
                })
            
            if not resume_data.get('phone'):
                suggestions.append({
                    'category': 'Formatting',
                    'priority': 'High',
                    'suggestion': 'Include a phone number in your contact information.',
                    'impact': '+25 points'
                })
        
        # Completeness suggestions
        if scores['completeness'] < 80:
            suggestions.append({
                'category': 'Completeness',
                'priority': 'Medium',
                'suggestion': 'Ensure all essential sections are present: Contact Info, Experience, Education, Skills.',
                'impact': '+10-20 points'
            })
        
        # Impact suggestions
        if scores['impact'] < 70:
            suggestions.append({
                'category': 'Impact',
                'priority': 'Medium',
                'suggestion': 'Highlight specific achievements and results. Use metrics to quantify your impact.',
                'impact': '+10-15 points'
            })
        
        # If no suggestions, provide positive feedback
        if not suggestions:
            suggestions.append({
                'category': 'General',
                'priority': 'Low',
                'suggestion': 'Your resume has excellent ATS compatibility! Consider keeping it updated with your latest achievements.',
                'impact': 'Maintain current score'
            })
        
        return suggestions
    
    def _get_rating(self, score: float) -> str:
        """Get rating category based on score"""
        if score >= 80:
            return 'Excellent'
        elif score >= 60:
            return 'Good'
        elif score >= 40:
            return 'Fair'
        else:
            return 'Needs Improvement'