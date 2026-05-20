"""
app.py
------
Streamlit frontend for the AI Research Report Generator.
Communicates with the FastAPI backend to fetch generated reports.
"""

import streamlit as st
import requests
from datetime import datetime

# Configuration

# Backend API URL — change this if your FastAPI server runs on a different port
BACKEND_URL = "http://localhost:8000"
GENERATE_ENDPOINT = f"{BACKEND_URL}/generate"


# Page Setup 

st.set_page_config(
    page_title="AI Research Report Generator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# Custom CSS

st.markdown("""
    <style>
        /* Center the main title */
        .main-title {
            text-align: center;
            font-size: 2.4rem;
            font-weight: 700;
            color: #1a1a2e;
            margin-bottom: 0.2rem;
        }
        .subtitle {
            text-align: center;
            color: #6c757d;
            font-size: 1rem;
            margin-bottom: 2rem;
        }
         /* Style the report output box */
        .report-box {
            background-color: #1e1e1e;
            border-left: 4px solid #4f8bf9;
            padding: 1.5rem;
            border-radius: 8px;
            font-size: 0.95rem;
            line-height: 1.7;
            color: #e0e0e0;
        }
        /* Meta info bar */
        .meta-info {
            background-color: #2a2a2a;
            padding: 0.6rem 1rem;
            border-radius: 6px;
            font-size: 0.85rem;
            color: #cccccc;
            margin-bottom: 1rem;
        }
        /* Footer */
        .footer {
            text-align: center;
            font-size: 0.8rem;
            color: #aaa;
            margin-top: 3rem;
        }
    </style>
""", unsafe_allow_html=True)


# Header

st.markdown('<div class="main-title">📄 AI Research Report Generator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Enter any research topic and get a detailed, structured report powered by Groq AI.</div>',
    unsafe_allow_html=True,
)
st.divider()


# Sidebar — About

with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This app generates **structured AI research reports** on any topic using:
    - 🔷 **FastAPI** — Backend server
    - 🧠 **Groq (LLaMA 3)** — LLM engine
    - 🎨 **Streamlit** — Frontend UI

    ---
    **Report Sections:**
    1. Executive Summary
    2. Introduction
    3. Core Concepts
    4. Current State
    5. Applications
    6. Challenges
    7. Future Directions
    8. Conclusion
    9. References

    ---
    **Example Topics:**
    - *Transformer models in NLP*
    - *Reinforcement Learning from Human Feedback*
    - *RAG (Retrieval Augmented Generation)*
    - *Quantum Computing applications*
    """)


# Main Input Area

col1, col2, col3 = st.columns([1, 4, 1])

with col2:
    # Text input for the research topic
    topic = st.text_input(
        label="🔍 Research Topic",
        placeholder="e.g., Transformer models in Natural Language Processing",
        help="Enter a clear and specific topic for the best results.",
        max_chars=300,
    )

    # Generate button
    generate_btn = st.button(
        label="⚡ Generate Report",
        type="primary",
        use_container_width=True,
        disabled=(not topic.strip()),
    )


# Report Generation 

if generate_btn and topic.strip():

    with st.spinner("🧠 Generating your research report... This may take 15–30 seconds."):

        try:
            # Send POST request to FastAPI backend
            response = requests.post(
                GENERATE_ENDPOINT,
                json={"topic": topic.strip()},
                timeout=120,   # Allow up to 2 minutes for long reports
            )

            if response.status_code == 200:
                data = response.json()

                # Success
                st.success("✅ Report generated successfully!")

                # Meta information bar
                generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.markdown(
                    f'<div class="meta-info">'
                    f'🤖 <b>Model:</b> {data["model"]} &nbsp;|&nbsp; '
                    f'🔢 <b>Tokens used:</b> {data["tokens_used"]} &nbsp;|&nbsp; '
                    f'🕒 <b>Generated at:</b> {generated_at}'
                    f'</div>',
                    unsafe_allow_html=True,
                )

                # Report title
                st.subheader(f"📑 Report: {data['topic']}")

                # Display the report content in a styled container
                st.markdown(
                    f'<div class="report-box">{data["report"].replace(chr(10), "<br>")}</div>',
                    unsafe_allow_html=True,
                )

                st.divider()

                # Download Button
                # Prepare the report as a downloadable .txt file
                download_content = (
                    f"AI Research Report\n"
                    f"{'=' * 60}\n"
                    f"Topic: {data['topic']}\n"
                    f"Model: {data['model']}\n"
                    f"Tokens Used: {data['tokens_used']}\n"
                    f"Generated At: {generated_at}\n"
                    f"{'=' * 60}\n\n"
                    f"{data['report']}"
                )

                # Sanitize the topic to create a safe filename
                safe_topic = "".join(
                    c if c.isalnum() or c in " _-" else "_"
                    for c in data["topic"]
                ).strip().replace(" ", "_")[:50]

                st.download_button(
                    label="📥 Download Report (.txt)",
                    data=download_content,
                    file_name=f"report_{safe_topic}.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

            else:
                # API Error 
                error_detail = response.json().get("detail", "Unknown error from backend.")
                st.error(f"❌ Backend error ({response.status_code}): {error_detail}")

        except requests.exceptions.ConnectionError:
            st.error(
                "🔌 **Cannot connect to the backend.**\n\n"
                "Make sure FastAPI is running:\n"
                "```\ncd backend\npython main.py\n```"
            )

        except requests.exceptions.Timeout:
            st.error(
                "⏱️ **Request timed out.** The report is taking too long to generate. "
                "Try a simpler topic or try again in a few seconds."
            )

        except Exception as e:
            st.error(f"⚠️ Unexpected error: {str(e)}")


elif generate_btn and not topic.strip():
    st.warning("⚠️ Please enter a research topic before clicking Generate.")


# Footer

st.markdown(
    '<div class="footer">Built with ❤️ using FastAPI · Streamlit · Groq (LLaMA 3)</div>',
    unsafe_allow_html=True,
)
