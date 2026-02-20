# infrastructure/ai_provider.py

from abc import ABC, abstractmethod
from domain.models import JobAnalysis, RawExtractor, StrategicAdvice


class AIProvider(ABC):

    @abstractmethod
    def analyze_job(self, text: str) -> JobAnalysis:
        pass

    @abstractmethod
    def extract_raw(self, text: str) -> RawExtractor:
        pass

    @abstractmethod
    def generate_advice(self, raw: RawExtractor) -> StrategicAdvice:
        pass

    @abstractmethod
    def validator(self, text: str, raw: RawExtractor) -> bool:
        pass