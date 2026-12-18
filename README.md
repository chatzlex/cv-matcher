# CV Matcher

A small FastAPI service that extracts skills from CV text and compares them
with the skills required by a job posting.

## What it does

- `POST /parse` takes the text of a CV and returns the word count and the skills it found.
- `POST /match` takes a CV and a job posting and returns which skills match, which are missing, and a match percentage.

Skills are detected by comparing words in the text against a fixed list
(Python, Java, SQL, C, Docker, Node.js, C++, C#).

## How to run

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs to try the endpoints in the browser.

## Examples

`POST /parse`

```json
{"text": "I know Python. I also use SQL, and C."}
```

Response:

```json
{"word_count": 9, "skills": ["c", "python", "sql"]}
```

`POST /match`

```json
{
  "cv_text": "I know Python and SQL, and some Java",
  "job_text": "We need Python, SQL and Docker experience"
}
```

Response:

```json
{
  "common_skills": ["python", "sql"],
  "missing_skills": ["docker"],
  "match_percentage": 66.67
}
```

The percentage is the share of the job's skills that the CV covers.

## Limitations and next steps

- The skill list is fixed, so synonyms and unknown skills are not detected.
- If the job posting contains no known skill, the percentage is 0.
- Next: a smarter way to extract skills.
- Hyphenated words such as `python-based` are not split, so the skill inside them is not detected.

## Tests

```bash
pip install pytest httpx
pytest
```

## Run with Docker

```bash
docker build -t cv-matcher .
docker run -p 8000:8000 cv-matcher
```
