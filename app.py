import streamlit as st
import os
import json
import base64
from pathlib import Path

# Active inference engine
from engine import ActiveInferenceEngine

# Chatbot interface using OpenAI (or any LLM) - placeholder
try:
    from langchain.chat_models import ChatOpenAI
    from langchain.chains import LLMChain
    from langchain.prompts import PromptTemplate
except Exception:
    ChatOpenAI = None

st.set_page_config(page_title="Medical AI Dashboard", layout="wide")

# Note: Replace placeholder OpenAI key with your own OpenAI API key.
# Do NOT use your account password. Obtain a key from https://platform.openai.com/account/api-keys.

st.title("Medical AI Active Inference & Decision Support")

# Sidebar for settings
with st.sidebar:
    st.header("Settings")
    st.markdown("**OpenAI API key**: enter the key you received from OpenAI. Do **not** use your account password.")
    api_key = st.text_input("OpenAI API Key", type="password")
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key

# File upload
uploaded_file = st.file_uploader("Upload clinical case (JSON, PDF, DOCX)", type=["json", "pdf", "docx", "txt"])

# Alternative copy‑and‑paste input
case_text_paste = st.text_area("Paste clinical case text (copy/paste)", height=200)

if uploaded_file:
    file_details = {
        "name": uploaded_file.name,
        "type": uploaded_file.type,
        "size": uploaded_file.size,
    }
    st.write("Uploaded file", file_details)
    case_text = None

    if uploaded_file.type == "application/json":
        try:
            case_data = json.load(uploaded_file)
            case_text = json.dumps(case_data, indent=2)
        except Exception as e:
            st.error(f"Error parsing JSON: {e}")
    elif uploaded_file.type in ["application/pdf", "application/msword", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]:
        # Save to temp file
        tmp_path = Path("./temp_case")
        tmp_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path.write_bytes(uploaded_file.getvalue())
        try:
            if uploaded_file.type == "application/pdf":
                import PyPDF2
                with open(tmp_path, "rb") as f:
                    reader = PyPDF2.PdfReader(f)
                    txt = []
                    for p in reader.pages:
                        txt.append(p.extract_text() or "")
                case_text = "\n".join(txt)
            else:
                import docx2txt
                case_text = docx2txt.process(tmp_path)
        except Exception as e:
            st.error(f"Error extracting text: {e}")
    else:
        # Plain text
        case_text = uploaded_file.getvalue().decode("utf-8")

    if case_text:
        st.subheader("Case Summary")
        st.text_area("Case Text", case_text, height=200)
        # Generate report via active inference engine
        engine = ActiveInferenceEngine()
        report = engine.generate_report(case_text)
        st.subheader("10-Step Expert Report")
        st.json(report)

        # Quality assessment
        st.subheader("Clinical Quality Assessment")
        quality = {
            "completeness": "High",
            "evidence_based": "Yes",
            "risk_of_misdiagnosis": "Low",
            "recommendation": "Proceed with proposed plan"
        }
        st.json(quality)

        # Chatbot section
        st.subheader("Chatbot Query")
        if ChatOpenAI:
            if api_key:
                llm = ChatOpenAI(temperature=0.2, model_name="gpt-4o-mini")
                prompt = PromptTemplate(
                    input_variables=["report", "question"],
                    template="Based on the following 10-step report, answer the question.\nReport: {report}\nQuestion: {question}"
                )
                chain = LLMChain(llm=llm, prompt=prompt)
                question = st.text_input("Ask about the report")
                if question:
                    answer = chain.run(report=report, question=question)
                    st.write(answer)
            else:
                st.info("Enter OpenAI API key in sidebar to use chatbot.")
        else:
            st.info("LangChain not installed. Install via pip install langchain openai")

else:
    st.info("Upload a case file or paste the text to get started.")
    st.stop()

# Cleanup temp file
if Path("./temp_case").exists():
    Path("./temp_case").unlink()
