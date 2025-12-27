import re
import os
from pdfminer.high_level import extract_text as extract_pdf_text
from docx import Document

class ResumeParser:
    """Parse resumes and extract structured information"""
    
    def __init__(self):
        """Initialize parser"""
        # Common skill keywords
        self.skills_keywords = {
            'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 
                          'swift', 'kotlin', 'go', 'rust', 'typescript', 'scala', 'r'],
            'web': ['html', 'css', 'react', 'angular', 'vue', 'node.js', 'nodejs', 'django', 
                   'flask', 'spring', 'express', 'nextjs', 'gatsby', 'asp.net', 'laravel'],
            'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'oracle', 'redis',
                        'cassandra', 'dynamodb', 'sqlite', 'mariadb', 'neo4j'],
            'cloud': ['aws', 'azure', 'gcp', 'google cloud', 'docker', 'kubernetes', 'jenkins',
                     'terraform', 'ansible', 'cloudformation', 'heroku'],
            'data_science': ['machine learning', 'deep learning', 'tensorflow', 
                           'pytorch', 'pandas', 'numpy', 'scikit-learn', 'nlp', 'keras',
                           'data analysis', 'statistics', 'tableau', 'power bi'],
            'mobile': ['android', 'ios', 'react native', 'flutter', 'swift', 'kotlin'],
            'other': ['git', 'github', 'gitlab', 'agile', 'scrum', 'rest api', 'graphql', 
                     'microservices', 'ci/cd', 'devops', 'linux', 'unix']
        }
        
        # Education degree patterns
        self.degree_patterns = [
            r'ph\.?d', r'doctorate', r'bachelor', r'master', r'mba', 
            r'b\.?tech', r'b\.?e', r'm\.?tech', r'm\.?e', 
            r'b\.?s\.?c?', r'm\.?s\.?c?', r'bca', r'mca',
            r'b\.?a', r'm\.?a'
        ]
    
    def parse_file(self, file_path):
        """Parse resume file and extract information"""
        text = self._extract_text(file_path)
        
        parsed_data = {
            'raw_text': text,
            'candidate_name': self._extract_name(text),
            'email': self._extract_email(text),
            'phone': self._extract_phone(text),
            'skills': self._extract_skills(text),
            'experience': self._extract_experience(text),
            'education': self._extract_education(text),
            'certifications': self._extract_certifications(text),
            'years_of_experience': self._calculate_experience(text),
            'highest_degree': self._get_highest_degree(text)
        }
        
        return parsed_data
    
    def _extract_text(self, file_path):
        """Extract text from different file formats"""
        try:
            if file_path.endswith('.pdf'):
                return extract_pdf_text(file_path)
            elif file_path.endswith('.docx'):
                doc = Document(file_path)
                return '\n'.join([para.text for para in doc.paragraphs])
            elif file_path.endswith('.txt'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read()
            else:
                raise ValueError(f"Unsupported file format: {file_path}")
        except Exception as e:
            raise Exception(f"Error extracting text: {str(e)}")
    
    def _extract_name(self, text):
        """Extract candidate name from resume"""
        # First line often contains name
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        for line in lines[:5]:
            # Name is usually 2-4 words, no special characters
            words = line.split()
            if 2 <= len(words) <= 4:
                if all(word.replace('.', '').isalpha() for word in words):
                    return line
        
        return "Unknown"
    
    def _extract_email(self, text):
        """Extract email address"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else None
    
    def _extract_phone(self, text):
        """Extract phone number"""
        phone_patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\+?\d{10,}',
        ]
        
        for pattern in phone_patterns:
            phones = re.findall(pattern, text)
            if phones:
                return phones[0]
        return None
    
    def _extract_skills(self, text):
        """Extract technical skills"""
        text_lower = text.lower()
        found_skills = []
        seen_skills = set()
        
        for category, skills in self.skills_keywords.items():
            for skill in skills:
                # Use word boundaries to avoid partial matches
                pattern = r'\b' + re.escape(skill) + r'\b'
                if re.search(pattern, text_lower) and skill not in seen_skills:
                    found_skills.append(skill.title())
                    seen_skills.add(skill)
        
        return found_skills
    
    def _extract_experience(self, text):
        """Extract work experience"""
        experience = []
        
        # Look for company names with date ranges
        # Pattern: Company Name | 2019 - 2021
        pattern = r'([A-Z][A-Za-z0-9\s&.,]+)\s*[\|•\-]\s*(\d{4})\s*[-–]\s*(\d{4}|Present|Current)'
        matches = re.finditer(pattern, text, re.MULTILINE)
        
        for match in matches:
            company = match.group(1).strip()
            start_year = match.group(2)
            end_year = match.group(3)
            
            if len(company) > 2 and len(company) < 100:
                experience.append({
                    'company': company,
                    'duration': f"{start_year} - {end_year}",
                    'position': 'Not specified'
                })
        
        return experience[:5]  # Return max 5 experiences
    
    def _extract_education(self, text):
        """Extract education details"""
        education = []
        
        for pattern in self.degree_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                # Get context around the match
                start = max(0, match.start() - 100)
                end = min(len(text), match.end() + 100)
                context = text[start:end].strip()
                
                education.append({
                    'degree': match.group(0),
                    'context': context
                })
        
        return education[:3]  # Return max 3 education entries
    
    def _extract_certifications(self, text):
        """Extract certifications"""
        cert_keywords = ['certified', 'certification', 'certificate', 'cert.']
        certifications = []
        
        lines = text.split('\n')
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in cert_keywords):
                clean_line = line.strip()
                if clean_line and len(clean_line) < 200:
                    certifications.append(clean_line)
        
        return certifications[:5]
    
    def _calculate_experience(self, text):
        """Calculate years of experience"""
        # Find all years mentioned
        year_pattern = r'\b(19\d{2}|20[0-2]\d)\b'
        years = [int(y) for y in re.findall(year_pattern, text)]
        
        if len(years) >= 2:
            years = sorted(years)
            # Calculate from earliest to latest year
            return float(years[-1] - years[0])
        
        # Look for explicit experience mentions
        exp_patterns = [
            r'(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s*)?(?:experience|exp)',
            r'(?:experience|exp)\s*:?\s*(\d+)\+?\s*(?:years?|yrs?)'
        ]
        
        for pattern in exp_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                return float(matches[0])
        
        return 0.0
    
    def _get_highest_degree(self, text):
        """Get highest education degree"""
        text_lower = text.lower()
        
        if re.search(r'\b(phd|ph\.d|doctorate)\b', text_lower):
            return 'PhD'
        elif re.search(r'\b(master|m\.tech|m\.e|m\.s|m\.sc|mba|m\.a)\b', text_lower):
            return 'Masters'
        elif re.search(r'\b(bachelor|b\.tech|b\.e|b\.s|b\.sc|bca|b\.a)\b', text_lower):
            return 'Bachelors'
        
        return 'Not specified'