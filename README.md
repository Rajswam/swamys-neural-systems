# Medical AI Active Inference & Decision Support System

## 1. Source Papers

1. **Clinical Decision Making – Swamy’s CDS – AI LaTeX** (PDF) – Provides a blueprint for a clinician‑centric CDS, focusing on
   - *Clinical data integration* (EHR, imaging, lab results)
   - *Decision‑making workflow* (triage → diagnosis → treatment → follow‑up)
   - *User interface design* (dashboard, alerts, evidence tables)
   - *Evaluation metrics* (accuracy, user satisfaction, time‑to‑decision)

2. **Foundational Active Inference Model** (DOCX) – Introduces the active inference framework for medical reasoning:
   - *Generative model* of patient physiology and disease states
   - *Belief updates* via Bayesian inference and variational free‑energy minimisation
   - *Action selection* (treatment, tests, referrals) as policy optimisation
   - *Clinical utility* – real‑time, uncertainty‑aware recommendations

## 2. Integrated Architecture

```
+-----------------+      +-------------------+      +------------------+
|  Clinical Case  | ---> |  Inference Engine | ---> |  Recommendation   |
|  Upload/Upload   |      |  (Active Inference) |      |  (10‑step Report) |
+-----------------+      +-------------------+      +------------------+
            ^                          |                    |
            |                          v                    v
        Dashboard  <---  Chatbot  <---  LLM (OpenAI)   <---  User
```

* **Inference Engine** – Pyro/PyMC3 probabilistic model trained on historical cases. Takes structured case JSON and returns posterior over disease states and optimal policies.
* **Report Generator** – Formats the inference output into a 10‑step expert report (diagnosis, differential, tests, treatment, follow‑up, etc.) and a clinical‑quality checklist.
* **Dashboard** – Streamlit app for case upload, real‑time inference, report download, and action buttons (escalate, refer, etc.).
* **Chatbot** – LangChain wrapper around the same LLM that can interrogate the report, explain recommendations, and answer clinician questions.

## 3. File Layout

```
MedicalAI/
├── README.md
├── requirements.txt
├── model.py
└── dashboard.py
```

## 4. Quick Start

```bash
# 1. Create a virtualenv
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the dashboard
streamlit run dashboard.py
```

*Place your case data (JSON) in the dashboard, click **Run Inference**, then download the 10‑step report.*

## 5. Extending the System

* Add more modalities (imaging, genomics) → extend the generative model.
* Plug in a local LLM (e.g., Llama‑2) by changing the LangChain LLM wrapper.
* Use the **training** section (see `model.py`) to fine‑tune the inference engine on new cases.

---

**Note**: The code below is a minimal skeleton. Replace placeholders with actual data and model implementations.
