import re
import spacy
from app.config import Config

class JobParser:
    """Parse job descriptions and extract requirements"""
    
    def __init__(self):
        """Initialize parser with NLP model"""
        self.nlp = spacy.load(Config.SPACY_MODEL)
        
        # Common skill keywords
        self.tech_skills = [
            'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 
            'react', 'angular', 'vue', 'node.js', 'django', 'flask',
            'sql', 'mysql', 'postgresql', 'mongodb', 'aws', 'azure',
            'docker', 'kubernetes', 'git', 'machine learning', 'ai'
        ]
        
        # Experience patterns
        self.experience_patterns = [
            r'(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s*)?(?:experience|exp)',
            r'(?:minimum|min|at least)\s*(\d+)\s*(?:years?|yrs?)',
            r'(\d+)-(\d+)\s*(?:years?|yrs?)'
        ]
        
        # Education patterns
        self.education_keywords = [
            'bachelor', 'master', 'phd', 'degree', 'b.tech', 
            'b.e', 'm.tech', 'm.e', 'mba', 'graduate'
        ]
    
    def parse_job_description(self, job_data):
        """Parse job description and extract structured data"""
        description = job_data.get('description', '')
        
        parsed_data = {
            'title': job_data.get('title', ''),
            'company': job_data.get('company', ''),
            'location': job_data.get('location', ''),
            'description': description,
            'required_skills': self._extract_skills(description, required=True),
            'preferred_skills': self._extract_skills(description, required=False),
            'required_experience': self._extract_experience(description),
            'required_education': self._extract_education(description),
            'responsibilities': self._extract_responsibilities(description)
        }
        
        return parsed_data
    
    def _extract_skills(self, text, required=True):
        """Extract required or preferred skills"""
        text_lower = text.lower()
        found_skills = []
        
        # Split into sections
        if required:
            section_keywords = ['required', 'must have', 'qualifications']
        else:
            section_keywords = ['preferred', 'nice to have', 'bonus']
        
        # Find relevant section
        relevant_text = text_lower
        for keyword in section_keywords:
            if keyword in text_lower:
                start = text_lower.find(keyword)
                relevant_text = text_lower[start:start+1000]
                break
        
        # Extract skills
        for skill in self.tech_skills:
            if skill in relevant_text:
                found_skills.append(skill)
        
        # Use NLP to find additional technical terms
        doc = self.nlp(text)
        for token in doc:
            if token.pos_ in ['NOUN', 'PROPN'] and len(token.text) > 2:
                if token.text.lower() not in found_skills and self._is_technical_term(token.text):
                    found_skills.append(token.text.lower())
        
        return list(set(found_skills))[:15]  # Return unique skills, max 15
    
    def _is_technical_term(self, term):
        """Check if term is likely a technical skill"""
        technical_indicators = [
            '.js', '.py', 'framework', 'library', 'sql', 
            'api', 'cloud', 'dev', 'dev'
        ]
        term_lower = term.lower()
        return any(indicator in term_lower for indicator in technical_indicators)
    
    def _extract_experience(self, text):
        """Extract required years of experience"""
        for pattern in self.experience_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                if isinstance(matches[0], tuple):
                    # Range pattern matched (e.g., 3-5 years)
                    return float(matches[0][0])
                else:
                    return float(matches[0])
        
        return 0.0
    
    def _extract_education(self, text):
        """Extract required education level"""
        text_lower = text.lower()
        
        if any(keyword in text_lower for keyword in ['phd', 'doctorate']):
            return 'PhD'
        elif any(keyword in text_lower for keyword in ['master', 'm.tech', 'm.e', 'mba']):
            return 'Masters'
        elif any(keyword in text_lower for keyword in ['bachelor', 'b.tech', 'b.e', 'degree']):
            return 'Bachelors'
        
        return 'Not specified'
    
    def _extract_responsibilities(self, text):
        """Extract job responsibilities"""
        responsibilities = []
        
        # Look for bullet points or numbered lists
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            # Check for common list indicators
            if re.match(r'^[\•\-\*\d+\.]\s+', line) or line.startswith('•'):
                clean_line = re.sub(r'^[\•\-\*\d+\.]\s+', '', line).strip()
                if len(clean_line) > 10:  # Meaningful content
                    responsibilities.append(clean_line)
        
        return responsibilities[:10]  # Return max 10 responsibilities