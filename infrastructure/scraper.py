# infrastructure/scraper_provider.py

from abc import ABC, abstractmethod

class Scraper(ABC):

    @abstractmethod
    def scrape(self, url: str) -> str:
        pass