import json, random

# Simple placeholder inference model

def generate_report(case_text: str):
    """Generate a 10‑step expert report from case text.
    This is a stub – replace with a real probabilistic or LLM pipeline.
    """
    words = case_text.split()
    word_count = len(words)
    diag = random.choice(["Hypertension", "Diabetes Mellitus", "Acute Appendicitis", "Pneumonia", "Migraine"])
    tests = ["CBC", "CMP", "Chest X‑ray", "CT abdomen", "MRI brain"]
    treatment = ["Antihypertensives", "Insulin", "Appendectomy", "Antibiotics", "Analgesics"]
    steps = [
        {"step": i, "description": f"Step {i} placeholder content."}
        for i in range(1, 11)
    ]
    report = {
        "summary": f"Case with {word_count} words, provisional diagnosis: {diag}.",
        "diagnosis": diag,
        "tests": tests[:min(3, word_count % 5)],
        "treatment": treatment[:min(2, word_count % 4)],
        "steps": steps,
    }
    return report

if __name__ == "__main__":
    sample = "Patient presents with chest pain, shortness of breath, and dizziness. Family history includes hypertension."
    print(json.dumps(generate_report(sample), indent=2))

# Note: Replace generate_report with a real inference pipeline.
