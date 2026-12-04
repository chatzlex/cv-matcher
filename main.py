import re
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

SKILLS = ["python", "java", "sql", "c"]


class CVInput(BaseModel):
    text: str


@app.post("/parse")
def parse_cv(payload: CVInput):
    tokens = re.findall(r"[a-zA-Z0-9+#.-]+", payload.text.lower())
    clean_tokens = [token.rstrip(".") for token in tokens if token.rstrip(".")]
    word_count = len(clean_tokens)
    found_skills = sorted({token for token in clean_tokens if token in SKILLS})

    return {
        "word_count": word_count,
        "skills": found_skills,
    }