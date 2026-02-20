# services/job_analysis_service.py

from infrastructure.ai_provider import AIProvider
from infrastructure.scraper import Scraper
from domain.models import JobAnalysis


class JobAnalysisService:

    def __init__(self, ai_provider: AIProvider, scraper: Scraper):
        self.ai_provider = ai_provider
        self.scraper = scraper

    def analyze_text(self, text: str) -> JobAnalysis:
        return self.ai_provider.analyze_job(text)

    def analyze_from_url(self, url: str) -> JobAnalysis:
        text = self.scraper.scrape(url)
        return self.analyze_text(text)
    
    def analize_multi_agent(self, url: str):
        text = self.scraper.scrape(url)

        # Agent 1
        raw = self.ai_provider.extract_raw(text)

        # Validator
        is_valid = self.ai_provider.validator(text, raw)

        if not is_valid:
            raise RuntimeError("Validarea extragerii a eșuat. ")
        
        # Agent 2 - Counselor
        advice = self.ai_provider.generate_advice(raw)

        return raw, advice

            