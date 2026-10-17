import re
import math
from collections import Counter
from typing import List, Dict

# Simple symptom list for demo purposes
SYMPTOMS = {
    "pain", "fever", "cough", "headache", "shortness of breath",
    "dizziness", "nausea", "vomiting", "fatigue", "chest pain"
}

# Dummy disease models with symptom likelihoods
DISEASES = {
    "Hypertension": {"blood pressure": 0.9, "headache": 0.3, "dizziness": 0.2},
    "Diabetes Mellitus": {"fatigue": 0.6, "polydipsia": 0.4, "polyuria": 0.4},
    "Acute Appendicitis": {"pain": 0.8, "fever": 0.5, "nausea": 0.6},
    "Pneumonia": {"cough": 0.7, "fever": 0.8, "shortness of breath": 0.6},
    "Migraine": {"headache": 0.9, "nausea": 0.5, "photophobia": 0.3}
}

class ActiveInferenceEngine:
    def __init__(self, diseases: Dict[str, Dict[str, float]] = None):
        self.diseases = diseases or DISEASES
        self.priors = {d: 1/len(self.diseases) for d in self.diseases}

    def _extract_symptoms(self, text: str) -> List[str]:
        # Very naive extraction: find any known symptom word
        text = text.lower()
        found = [s for s in SYMPTOMS if s in text]
        return found

    def _compute_likelihood(self, disease: str, symptoms: List[str]) -> float:
        # Naive product of likelihoods for each symptom
        probs = self.diseases[disease]
        likelihood = 1.0
        for s in symptoms:
            p = probs.get(s, 0.1)  # unseen symptoms get small likelihood
            likelihood *= p
        return likelihood

    def posterior(self, symptoms: List[str]) -> Dict[str, float]:
        unnorm = {}
        for d in self.diseases:
            unnorm[d] = self.priors[d] * self._compute_likelihood(d, symptoms)
        total = sum(unnorm.values())
        return {d: unnorm[d]/total for d in unnorm}

    def recommend_tests(self, posterior: Dict[str, float]) -> List[str]:
        # Pick top‑3 diseases with highest posterior and return their key symptoms
        top = sorted(posterior.items(), key=lambda x: x[1], reverse=True)[:3]
        tests = []
        for d, _ in top:
            tests.extend(list(self.diseases[d].keys()))
        return sorted(set(tests))[:5]

    def generate_report(self, case_text: str) -> Dict:
        symptoms = self._extract_symptoms(case_text)
        post = self.posterior(symptoms)
        diagnosis = max(post.items(), key=lambda x: x[1])[0]
        tests = self.recommend_tests(post)
        steps = [
            {"step": i+1, "description": f"Step {i+1} placeholder"}
            for i in range(10)
        ]
        return {
            "summary": f"Case with {len(symptoms)} symptoms, provisional diagnosis: {diagnosis}.",
            "diagnosis": diagnosis,
            "symptoms": symptoms,
            "tests": tests,
            "steps": steps,
            "posterior": post
        }

# If run as script, demo on sample
if __name__ == "__main__":
    engine = ActiveInferenceEngine()
    sample = "Patient presents with chest pain, shortness of breath, and dizziness. Family history includes hypertension."
    report = engine.generate_report(sample)
    import json
    print(json.dumps(report, indent=2))
