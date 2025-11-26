"""Pydantic Schemas for Request/Response"""
from pydantic import BaseModel
from typing import Optional, List


class CareerRecommendationRequest(BaseModel):
    """Career recommendation request"""
    current_role: str
    years_experience: float
    education: str
    current_salary: float


class FresherRecommendationRequest(BaseModel):
    """Fresher recommendation request"""
    skills: List[str]


class SkillRecommendation(BaseModel):
    """Skill recommendation response"""
    next_role: str
    predicted_salary: float
    salary_increase: float
    skills_to_learn: str


class CulturalMatchRequest(BaseModel):
    """Cultural match request"""
    preferences: dict
    top_n: Optional[int] = 5
