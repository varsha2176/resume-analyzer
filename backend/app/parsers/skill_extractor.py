import re
from typing import List, Set

class SkillExtractor:
    """
    Advanced skill extraction from job descriptions and resumes
    """
    
    def __init__(self):
        # Common technical skills
        self.tech_skills = {
            # Programming Languages
            'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'ruby', 'go', 'rust',
            'php', 'swift', 'kotlin', 'scala', 'r', 'matlab', 'perl', 'shell', 'bash',
            
            # Web Technologies
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django',
            'flask', 'spring', 'asp.net', 'jquery', 'bootstrap', 'tailwind',
            
            # Databases
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'cassandra', 'oracle',
            'sqlite', 'dynamodb', 'elasticsearch',
            
            # Cloud & DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'terraform',
            'ansible', 'git', 'github', 'gitlab', 'ci/cd', 'devops',
            
            # Data Science & ML
            'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn',
            'pandas', 'numpy', 'data analysis', 'statistics', 'nlp', 'computer vision',
            
            # Other Technical
            'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'jira',
            'linux', 'unix', 'windows server', 'networking', 'security'
        }
        
        # Common soft skills
        self.soft_skills = {
            'leadership', 'communication', 'teamwork', 'problem solving',
            'analytical', 'critical thinking', 'project management',
            'time management', 'adaptability', 'creativity'
        }
        
        # Certifications
        self.certifications = {
            'pmp', 'aws certified', 'azure certified', 'cissp', 'ceh',
            'comptia', 'ccna', 'ccnp', 'cisa', 'cism'
        }
    
    def extract_skills_from_text(self, text: str) -> List[str]:
        """
        Extract skills from text using pattern matching and keyword detection
        """
        if not text:
            return []
        
        text_lower = text.lower()
        found_skills = set()
        
        # Find technical skills
        for skill in self.tech_skills:
            if skill in text_lower:
                found_skills.add(skill.title())
        
        # Find soft skills
        for skill in self.soft_skills:
            if skill in text_lower:
                found_skills.add(skill.title())
        
        # Find certifications
        for cert in self.certifications:
            if cert in text_lower:
                found_skills.add(cert.upper())
        
        # Extract programming patterns
        # Pattern: Python 3.x, Java 8, etc.
        prog_patterns = re.findall(r'\b([A-Z][a-z]+(?:\+\+|#)?)\s*\d+(?:\.\d+)?', text)
        for skill in prog_patterns:
            if skill.lower() in self.tech_skills:
                found_skills.add(skill)
        
        return sorted(list(found_skills))
    
    def extract_explicit_skills(self, skills_text: str) -> List[str]:
        """
        Extract skills from explicitly provided skills list
        (comma-separated or newline-separated)
        """
        if not skills_text:
            return []
        
        # Split by newlines and commas
        skills = re.split(r'[,\n]+', skills_text)
        
        # Clean and filter
        cleaned_skills = []
        for skill in skills:
            skill = skill.strip()
            if skill and len(skill) > 1:
                cleaned_skills.append(skill.title())
        
        return cleaned_skills
    
    def merge_skills(self, explicit_skills: List[str], extracted_skills: List[str]) -> List[str]:
        """
        Merge explicit and extracted skills, removing duplicates
        """
        all_skills = set()
        
        # Add explicit skills (higher priority)
        for skill in explicit_skills:
            all_skills.add(skill.lower())
        
        # Add extracted skills
        for skill in extracted_skills:
            all_skills.add(skill.lower())
        
        # Return sorted, title-cased list
        return sorted([skill.title() for skill in all_skills])