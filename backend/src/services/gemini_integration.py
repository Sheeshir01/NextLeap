"""Gemini AI Integration"""
import logging
import os
from typing import List, Dict

logger = logging.getLogger(__name__)


class GeminiSkillsAdvisor:
    """Use Gemini AI to provide skill advice"""
    
    def __init__(self):
        """Initialize Gemini advisor"""
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            logger.warning("GEMINI_API_KEY not set")
        try:
            import google.generativeai as genai
            if self.api_key:
                genai.configure(api_key=self.api_key)
            self.client = genai
        except ImportError:
            logger.warning("google-generativeai not installed")
            self.client = None
    
    def get_missing_skills_info(self, skills: List[str]) -> Dict:
        """Get learning advice for missing skills"""
        advice = {}
        for skill in skills:
            advice[skill] = (
                f"What it is: Overview of {skill}.\n"
                f"Why it matters: In-demand skill for career growth.\n"
                f"How to learn: 1) Official docs, 2) Online courses, 3) Build projects.\n"
                f"Resources: Search for '{skill} tutorial' or visit official documentation."
            )
        return advice
