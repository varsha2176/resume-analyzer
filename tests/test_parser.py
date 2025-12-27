
import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app.parsers.resume_parser import ResumeParser
from backend.app.parsers.job_parser import JobParser

class TestResumeParser(unittest.TestCase):
    """Test cases for ResumeParser"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.parser = ResumeParser()
        
    def test_extract_email(self):
        """Test email extraction"""
        text = "Contact me at john.doe@email.com for more info"
        email = self.parser._extract_email(text)
        self.assertEqual(email, "john.doe@email.com")
    
    def test_extract_phone(self):
        """Test phone extraction"""
        text = "Call me at +1-555-123-4567"
        phone = self.parser._extract_phone(text)
        self.assertIsNotNone(phone)
    
    def test_extract_skills(self):
        """Test skill extraction"""
        text = "I have experience with Python, JavaScript, React, and SQL databases"
        skills = self.parser._extract_skills(text)
        self.assertGreater(len(skills), 0)
        skill_names = [s['skill'] for s in skills]
        self.assertIn('python', skill_names)
        self.assertIn('javascript', skill_names)
    
    def test_calculate_experience(self):
        """Test experience calculation"""
        text = "Worked from 2018 to 2023 as a software engineer"
        years = self.parser._calculate_experience(text)
        self.assertGreater(years, 0)


class TestJobParser(unittest.TestCase):
    """Test cases for JobParser"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.parser = JobParser()
    
    def test_extract_experience(self):
        """Test experience requirement extraction"""
        text = "Minimum 5 years of experience required"
        years = self.parser._extract_experience(text)
        self.assertEqual(years, 5.0)
    
    def test_extract_education(self):
        """Test education requirement extraction"""
        text = "Bachelor's degree in Computer Science required"
        edu = self.parser._extract_education(text)
        self.assertEqual(edu, 'Bachelors')


if __name__ == '__main__':
    unittest.main()