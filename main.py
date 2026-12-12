import re
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

SKILLS = ["python", "java", "sql", "c", "docker", "node.js", "c++", "c#"]


class CVInput(BaseModel):
    text: str


class MatchInput(BaseModel):
    cv_text: str
    job_text: str


def extract_skills(text):
    tokens = re.findall(r"[a-zA-Z0-9+#.-]+", text.lower())
    clean_tokens = [t.rstrip(".") for t in tokens if t.rstrip(".")]
    return {t for t in clean_tokens if t in SKILLS}


@app.post("/parse")
def parse_cv(payload: CVInput):
    tokens = re.findall(r"[a-zA-Z0-9+#.-]+", payload.text.lower())
    clean_tokens = [t.rstrip(".") for t in tokens if t.rstrip(".")]
    found_skills = extract_skills(payload.text)

    return {
        "word_count": len(clean_tokens),
        "skills": sorted(found_skills),
    }


@app.post("/match")
def match_cv(payload: MatchInput):
    cv_skills = extract_skills(payload.cv_text)
    job_skills = extract_skills(payload.job_text)

    common = cv_skills & job_skills
    missing = job_skills - cv_skills

    if len(job_skills) == 0:
        percentage = 0
    else:
        percentage = round(len(common) / len(job_skills) * 100, 2)

    return {
        "common_skills": sorted(common),
        "missing_skills": sorted(missing),
        "match_percentage": percentage,
    }
# Test build cache behavior in Docker
@app.post("/match")
def match_cv(payload: MatchInput):
    ...