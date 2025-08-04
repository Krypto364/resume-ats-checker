REQUIRED_KEYWORDS = [
    "python", "sql", "machine learning", "data analysis", "communication", "teamwork", "problem solving"
]

def calculate_ats_score(text):
    found = [kw for kw in REQUIRED_KEYWORDS if kw.lower() in text.lower()]
    score = int((len(found) / len(REQUIRED_KEYWORDS)) * 100)
    missing = list(set(REQUIRED_KEYWORDS) - set(found))
    return score, missing
