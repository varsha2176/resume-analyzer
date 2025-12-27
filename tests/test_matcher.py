import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app.matching.matcher import ResumeMatcher

class TestResumeMatcher(unittest.TestCase):
    """Test cases for ResumeMatcher"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.matcher = ResumeMatcher()
        
        self.sample_resume = {
            'skills': [
                {'skill': 'python', 'category': 'programming'},
                {'skill': 'javascript', 'category': 'programming'},
                {'skill': 'react', 'category': 'web'}
            ],
            'years_of_experience': 5.0,
            'highest_degree': 'Bachelors',
            'raw_text': 'Experienced software engineer with expertise in Python and JavaScript'
        }
        
        self.sample_job = {
            'required_skills': ['python', 'javascript', 'sql'],
            'preferred_skills': ['react', 'docker'],
            'required_experience': 3.0,
            'required_education': 'Bachelors',
            'description': 'Looking for a software engineer with Python experience'
        }
    
    def test_skill_match_calculation(self):
        """Test skill match score calculation"""
        score = self.matcher._calculate_skill_match(self.sample_resume, self.sample_job)
        self.assertGreater(score, 0)
        self.assertLessEqual(score, 100)
    
    def test_experience_match_calculation(self):
        """Test experience match score"""
        score = self.matcher._calculate_experience_match(self.sample_resume, self.sample_job)
        self.assertEqual(score, 100.0)  # Has more experience than required
    
    def test_education_match_calculation(self):
        """Test education match score"""
        score = self.matcher._calculate_education_match(self.sample_resume, self.sample_job)
        self.assertEqual(score, 100.0)  # Exact match
    
    def test_overall_match_calculation(self):
        """Test overall match calculation"""
        result = self.matcher.calculate_match(self.sample_resume, self.sample_job)
        
        self.assertIn('overall_score', result)
        self.assertIn('skill_score', result)
        self.assertIn('experience_score', result)
        self.assertIn('education_score', result)
        self.assertIn('matched_skills', result)
        self.assertIn('missing_skills', result)
        
        self.assertGreater(result['overall_score'], 0)
        self.assertLessEqual(result['overall_score'], 100)
    
    def test_skill_gap_analysis(self):
        """Test skill gap analysis"""
        matched, missing = self.matcher._analyze_skill_gap(self.sample_resume, self.sample_job)
        
        self.assertIsInstance(matched, list)
        self.assertIsInstance(missing, list)
        self.assertIn('python', matched)
        self.assertIn('javascript', matched)
        self.assertIn('sql', missing)


if __name__ == '__main__':
    unittest.main()