#main.py
import streamlit as st
import pandas as pd

from core.config import get_api_key
from infrastructure.groq_provider import GroqAIProvider
from infrastructure.web_scraper import WebScraper
from services.job_analysis_service import JobAnalysisService


# ==============================================================================
# PAGE CONFIG
# ==============================================================================
st.set_page_config(
    page_title="GenAI Headhunter",
    page_icon="🕵️",
    layout="wide"
)

# ==============================================================================
# LOAD API KEY (.env ONLY)
# ==============================================================================
try:
    api_key = get_api_key()
except RuntimeError:
    st.error("⛔ Missing GROQ_API_KEY in .env file")
    st.stop()

# ==============================================================================
# DEPENDENCY INJECTION
# ==============================================================================
ai_provider = GroqAIProvider(api_key)
scraper = WebScraper()
service = JobAnalysisService(ai_provider, scraper)

# ==============================================================================
# SIDEBAR
# ==============================================================================
with st.sidebar:
    st.header("🕵️ GenAI Headhunter")
    st.success("✅ API Key încărcat din .env")
    st.markdown("---")
    st.write("Acest tool demonstrează:")
    st.write("• Web Scraping (BS4)")
    st.write("• Secure Env Variables")
    st.write("• Structured Data (Pydantic)")

# ==============================================================================
# MAIN UI
# ==============================================================================
st.title("🕵️ GenAI Headhunter Assistant")
st.markdown("Transformă orice Job Description într-o analiză structurată folosind AI.")

tab1, tab2, tab3 = st.tabs(["🚀 Analiză Job", "📊 Market Scan (Batch)", "🧠 Multi-Agent Analysis"])


# ==============================================================================
# TAB 1 – SINGLE JOB
# ==============================================================================
with tab1:
    st.subheader("Analizează un Job URL")
    url_input = st.text_input("Introdu URL-ul:", placeholder="https://...")

    if st.button("Analizează Job", key="btn_single"):
        if not url_input:
            st.warning("Te rugăm introdu un URL.")
        else:
            try:
                with st.spinner("🕷️ Scraping & 🤖 AI Analysis..."):
                    data = service.analyze_from_url(url_input)

                # ===== DISPLAY =====
                st.divider()

                col_h1, col_h2 = st.columns([3, 1])

                with col_h1:
                    st.markdown(f"### {data.role_title}")
                    st.caption(
                        f"Companie: **{data.company_name}** | Nivel: **{data.seniority}**"
                    )

                with col_h2:
                    color = "normal" if data.match_score > 70 else "inverse"
                    st.metric(
                        "Quality Score",
                        f"{data.match_score}/100",
                        delta_color=color
                    )

                # Detalii
                c1, c2, c3 = st.columns(3)
                c1.info(f"**Remote:** {'Da' if data.location.is_remote else 'Nu'}")
                c2.success(f"**Tehnologii:** {len(data.tech_stack)}")
                c3.error(f"**Red Flags:** {len(data.red_flags)}")

                st.markdown(f"**📝 Rezumat:** {data.summary}")

                st.markdown("#### 🛠️ Tech Stack")
                st.write(", ".join([f"`{tech}`" for tech in data.tech_stack]))

                if data.red_flags:
                    st.markdown("#### 🚩 Avertismente")
                    for flag in data.red_flags:
                        st.warning(f"⚠️ {flag}")

            except Exception as e:
                 import traceback
                 traceback.print_exc()
                 st.error(f"Eroare procesare: {str(e)}")


# ==============================================================================
# TAB 2 – BATCH PROCESSING
# ==============================================================================
with tab2:
    st.subheader("📊 Compară mai multe joburi")
    urls_text = st.text_area(
        "Paste URL-uri (unul pe linie):",
        height=150
    )

    if st.button("Scanează Piața", key="btn_batch"):
        urls = [u.strip() for u in urls_text.split("\n") if u.strip()]

        if not urls:
            st.warning("Nu ai introdus link-uri.")
        else:
            results = []
            progress_bar = st.progress(0)
            status_text = st.empty()

            for i, link in enumerate(urls):
                status_text.text(f"Analizez {i+1}/{len(urls)}...")

                try:
                    res = service.analyze_from_url(link)

                    results.append({
                        "Role": res.role_title,
                        "Company": res.company_name,
                        "Seniority": res.seniority,
                        "Tech Stack Size": len(res.tech_stack),
                        "Score": res.match_score,
                    })

                except Exception:
                    pass  # continuăm chiar dacă unul eșuează

                progress_bar.progress((i + 1) / len(urls))

            status_text.text("Gata!")

            if results:
                df = pd.DataFrame(results)
                st.dataframe(df)

                st.markdown("### Distribuție Seniority")
                st.bar_chart(df["Seniority"].value_counts())

# ==============================================================================
# TAB 3 – MULTI-AGENT ANALYSIS
# ==============================================================================
with tab3:
    st.subheader("🧠 Multi-Agent Job Analysis")

    url_input_multi = st.text_input("Introdu URL-ul:", placeholder="https://...", key="multi_agent_url")

    if st.button("Rulează Multi-Agent", key="btn_multi"):
        if not url_input_multi:
            st.warning("Introdu un URL. ")
        else:
            try:
                with st.spinner("Running Extractor -> Counselor pipeline..."):
                    raw, advice = service.analize_multi_agent(url_input_multi)
                
                # ===== DISPLAY =====
                st.divider()
                    
                # ===== EXTRACTOR OUTPUT =====    
                st.markdown("🔎 Extracted Facts (Agent 1)")

                st.markdown("🛠️ Tech Stack")
                st.write(", ".join(raw.tech_stack))

                if raw.salary:
                    st.markdown("💰 Salary")
                    st.write(
                        f"{raw.salary.min} - {raw.salary.max} {raw.salary.currency}"
                    )

                if raw.location:
                    st.markdown("📍 Location")
                    st.write(
                        f"{raw.location.city}, {raw.location.country}"
                    )
                    st.write(
                        "Remote:", "Da" if raw.location.is_remote else "Nu"
                    )

                st.markdown("🎁 Beneficii")
                for b in raw.benefits:
                    st.write("-", b)

                st.markdown("📋 Cerinte")
                for r in raw.requirements:
                    st.write("-", r)

                st.divider()


                # ===== COUNSELOR OUTPUT =====
                st.markdown("🧠  Strategic Advice (Agent 2)")
                st.markdown("📊  Market-Fit")
                st.write(advice.market_fit)

                st.markdown("🎤 Interview questions")
                for q in advice.interview_questions:
                    st.write("-", q)

                st.markdown("💵 Salary negotioation tips")
                st.write(advice.salary_negotiation_tips)

                st.markdown("⚠️ Overall risk")
                st.write(advice.overall_risk.upper())

            except Exception as e:
                st.error(f"Eroare Multi-Agent: {str(e)}")