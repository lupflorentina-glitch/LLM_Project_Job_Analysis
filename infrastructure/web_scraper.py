# infrastructure/web_scraper.py

import requests
from bs4 import BeautifulSoup
import re
from infrastructure.scraper import Scraper


class WebScraper(Scraper):

    def scrape(self, url: str, max_chars: int = 3000) -> str:
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            raise RuntimeError(f"Failed to fetch page: {response.status_code}")

        soup = BeautifulSoup(response.content, "html.parser")

        for junk in soup(["script", "style", "nav", "footer", "header", "aside", "iframe"]):
            junk.decompose()

        text = soup.get_text(separator=" ", strip=True)
        text = re.sub(r"\s+", " ", text)

        return text[:max_chars]
