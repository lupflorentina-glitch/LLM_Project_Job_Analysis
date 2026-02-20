🕵️ LLM_Project_Job_Analysis
GenAI Job Analysis Tool – transforms job descriptions into structured data using LLMs.

⚡ Features
Job Analysis – extracts role, company, seniority, tech stack, salary, location (remote/on-site)
Raw Extraction – structured output from job description (RawExtractor)
Strategic Advice – career insights and negotiation tips (StrategicAdvice)
Red Flags Detection – highlights potential issues in job posts
Multi-Agent Pipeline – Extractor -> Validator -> Counselor
Batch Processing – analyze multiple job URLs at once

🏗️ Tech Stack
Python 3.11
Pydantic v2 for data validation & parsing
Streamlit for UI
BeautifulSoup + Requests for web scraping
Groq + Instructor for LLM integration

⚙️ Usage
1. Clone repo & install dependencies:
    - git clone https://github.com/<username>/LLM_Project_Job_Analysis.git
    - cd LLM_Project_Job_Analysis
    - pip install -r requirements.txt
2. Create a .env file locally:
   GROQ_API_KEY=<your_api_key>
3. Run Streamlit:
   streamlit run main.py
4. Enter a job URL to analyze (Tab Multi-Agent Job Analysis)
