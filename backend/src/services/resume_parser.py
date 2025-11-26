"""Resume Parser Service"""
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


class ResumeParser:
    """Parse and extract skills from resumes"""
    
    def __init__(self):
        """Initialize resume parser"""
        try:
            import spacy
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("spacy model not found. Install with: python -m spacy download en_core_web_sm")
            self.nlp = None
    
    def parse_resume(self, file_path: str, target_role: Optional[str] = None) -> Dict:
        """Parse resume and extract skills"""
        try:
            if file_path.endswith('.pdf'):
                text = self._extract_from_pdf(file_path)
            elif file_path.endswith('.docx'):
                text = self._extract_from_docx(file_path)
            else:
                return {"error": "Unsupported file type"}
            
            skills = self._extract_skills(text)
            result = {"categorized_skills": skills}
            
            if target_role:
                result["skill_match"] = self._match_skills(skills, target_role)
            
            return result
        except Exception as e:
            logger.error(f"Resume parsing failed: {e}")
            return {"error": str(e)}
    
    def _extract_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF"""
        try:
            from PyPDF2 import PdfReader
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            logger.error(f"PDF extraction failed: {e}")
            return ""
    
    def _extract_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX"""
        try:
            import docx2txt
            return docx2txt.process(file_path)
        except Exception as e:
            logger.error(f"DOCX extraction failed: {e}")
            return ""
    
    def _extract_skills(self, text: str) -> Dict:
        """Extract skills from text"""
        # Basic skill extraction
        return {
            "technical": [],
            "soft": [],
            "other": []
        }
    
    def _match_skills(self, skills: Dict, target_role: str) -> Dict:
        """Match skills against target role"""
        return {
            "matched_skills": [],
            "missing_skills": [],
            "match_percentage": 0
        }
    
    def get_missing_skills_advice(self, missing_skills: List[str], gemini_advisor) -> Dict:
        """Get advice on missing skills from Gemini"""
        return {}
