# domain/models.py

from typing import List, Literal, Optional
from pydantic import BaseModel, Field, field_validator

# ==============================
# SALARY MODEL
# ==============================
class SalaryRange(BaseModel):
    min: Optional[int] = Field(..., description="Salariul minim anual sau lunar, numeric")
    max: Optional[int] = Field(..., description="Salariul minim anual sau lunar, numeric")
    currency: Optional[str] = Field(..., description="Moneda salariului (ex: EUR, USD, RON)")

# ==============================
# LOCATION MODEL
# ==============================
class Location(BaseModel):
    city: str = Field(..., description="Orașul unde este poziția")
    country: str = Field(..., description="Țara unde este poziția")
    is_remote: bool = Field(..., description="True dacă jobul este remote sau hybrid, False dacă este on-site")

    @field_validator("is_remote", mode="before")
    @classmethod
    def validate_is_remote(cls, value):
        if isinstance(value, str):
            return value.lower() in ["true", "yes", "da", "remote", "hybrid"]
        if isinstance(value, bool):
            return value 
        
        return False


# ==============================
# RED FLAG MODEL
# ==============================
class RedFlag(BaseModel):
    severity: Literal["low", "medium", "high"]= Field(..., description="Nivelul de severitate al problemei")
    category: Literal["toxicity", "vague", "unrealistic"] = Field(..., description="Nivelul de severitate al problemei")


# ==============================
# AGENT 1 – RAW EXTRACTOR
# ==============================
class RawExtractor(BaseModel):
    tech_stack: List[str] = Field(..., description="Lista tehnologiilor menționate explicit în job description")
    salary: SalaryRange = Field(..., description="Intervalul salarial extras")
    benefits: List[str] = Field(..., description="Intervalul salarial extras")
    requirements: List[str] = Field(..., description="Lista beneficiilor oferite")
    location: Location = Field(..., description="Orașul, Țara unde este poziția")

# ==============================
# AGENT 2 – STRATEGIC ADVICE
# ==============================
class StrategicAdvice(BaseModel):
    market_fit: str = Field(..., description="Informații despre locația jobului")
    interview_questions: List[str] = Field(..., description="Evaluare a potrivirii jobului cu piața")
    salary_negotiation_tips: str = Field(..., description="Întrebări inteligente pentru interviu")
    overall_risk: Literal["low", "medium", "high"] = Field(..., description="Strategii pentru negocierea salariului")
    
# ==============================
# JOB ANALYSIS
# ==============================
class JobAnalysis(BaseModel):
    role_title: str = Field(..., description="Titlul jobului standardizat")
    company_name: str = Field(..., description="Numele companiei")
    seniority: Literal["Intern", "Junior", "Mid", "Senior", "Lead", "Architect"] = Field(..., description="Nivelul de experiență dedus")
    match_score: int = Field(..., ge=0, le=100, description="Scor 0-100: Calitatea descrierii jobului")
    tech_stack: List[str] = Field(..., description="Listă cu tehnologii specifice (ex: Python, AWS, React)")
    red_flags: List[str] = Field(..., description="Lista de semnale de alarmă (toxicitate, stres, vaguitate)")
    summary: str = Field(..., description="Un rezumat scurt al rolului (max 2 fraze) în limba română")
    red_flags: List[RedFlag] = Field(..., description="Nivelul general de risc al jobului")
    salary: SalaryRange = Field(..., description="Intervalul salarial asociat jobului")
    location: Location = Field(..., description="Orașul, Țara unde este poziția")


