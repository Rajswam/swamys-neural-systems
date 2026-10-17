@echo off
REM Run the MedicalAI Streamlit app
cd /d "%~dp0"
python -m streamlit run app.py
pause