import re

from .rules import RULES, REQUIRED

# Matches clause numbers like "1.", "2)", "3.1", "4.2.1" at the start of a line
CLAUSE_SPLIT = re.compile(r"(?m)^[ \t]*(\d+(?:\.\d+)+\.?|\d+[.)])[ \t]+(?=\S)")

WEIGHTS = {"High": 20, "Medium": 10}
MISSING_PENALTY = 5


def segment(text):
    """Split the contract into (clause_no, clause_text) pairs."""
    matches = list(CLAUSE_SPLIT.finditer(text))
    clauses = []
    if matches:
        for i, m in enumerate(matches):
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            clauses.append((m.group(1).strip(".) "), text[m.end():end].strip()))
    else:
        paras = [p.strip() for p in re.split(r"\n\s*\n", text) if len(p.strip()) > 30]
        clauses = [(str(i + 1), p) for i, p in enumerate(paras)]
    return clauses


def analyze(text):
    findings = []
    for clause_no, clause_text in segment(text):
        for rule in RULES:
            if re.search(rule["pattern"], clause_text, re.I):
                snippet = " ".join(clause_text.split())
                findings.append({
                    "type": rule["type"],
                    "risk": rule["risk"],
                    "clause_no": clause_no,
                    "why": rule["why"],
                    "suggestion": rule["suggestion"],
                    "text": snippet[:400],
                })

    missing = [name for name, pat in REQUIRED.items() if not re.search(pat, text, re.I)]

    score = sum(WEIGHTS.get(f["risk"], 0) for f in findings) + MISSING_PENALTY * len(missing)
    score = min(score, 100)
    level = "High" if score >= 60 else "Medium" if score >= 30 else "Low"

    # High risk first
    findings.sort(key=lambda f: 0 if f["risk"] == "High" else 1)
    return {"score": score, "level": level, "findings": findings, "missing": missing}
