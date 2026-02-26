# infrastructure/groq_provider.py

from groq import Groq
import instructor
from domain.models import JobAnalysis, RawExtractor, StrategicAdvice
from infrastructure.ai_provider import AIProvider

class GroqAIProvider(AIProvider):

    def __init__(self, api_key: str):
        client = Groq(api_key=api_key)
        self.client = instructor.from_groq(
            client,
            mode=instructor.Mode.TOOLS
        )

    def analyze_job(self, text: str) -> JobAnalysis:
        return self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            response_model=JobAnalysis,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Ești un Recruiter Expert în IT. "
                        "Analizează obiectiv job description-ul. "
                        "Identifică tech stack și red flags. "
                        "Răspunde strict în formatul cerut."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Analizează acest job description:\n\n{text}",
                },
            ],
            temperature=0.1,
        )
    
    # The Extractor
    def extract_raw(self, text: str) -> RawExtractor:
        return self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            response_model=RawExtractor,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Ești un Extractor strict."
                        "Extrage date brute din job description. "
                         "Reguli pentru location.is_remote:"
                            "- Dacă apare 'remote', 'full remote', 'work from home', 'WFH', 'remote friendly', setează is_remote=True."
                            "- Dacă apare 'hybrid', setează is_remote=True."
                            "- Dacă apare clar 'on-site only', setează is_remote=False."
                            "- Dacă nu este menționat nimic, setează False."
                            "- Dacă lipsește orașul sau țara, folosește 'Unknown'."
                            "- Nu folosi 'n/a'."
                    ),
                },
                {
                    "role" : "user",
                    "content" : text,
                },
            ],
            temperature = 0.0,
        )
    
    # The Counselor
    def generate_advice(self, raw: RawExtractor) -> StrategicAdvice:
        return self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            response_model=StrategicAdvice,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Ești un Consilier. "
                        "Oferă consultanță strategică în carieră pe baza datelor extrase despre locurile de muncă. "
                    ),
                },
                {
                    "role" : "user",
                    "content" : raw.model_dump_json(),
                },
            ],
            temperature = 0.7,
            
        )
     
    # Validator
    def validator(self, text: str, raw: RawExtractor) -> str:
        result = self.client.chat.completions.create(
             model="llama-3.3-70b-versatile",
             response_model=str,
             messages=[
                 {
                     "role": "system",
                     "content": "Ești un validator de extrageri din job description."
                 },
                 {
                    "role": "user",
                    "content": f"""
                    Original text: {text}

                    Extracted data:
                    {raw.model_dump_json()} """,
                },
             ],
             temperature = 0.0,
        )

        return result
