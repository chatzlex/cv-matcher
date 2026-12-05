# CV Matcher


A lightweight FastAPI service that parses resume text to count words and extract key technical skills.

## What it does
The API exposes a `POST /parse` endpoint that accepts raw CV text in JSON format (`{"text": "..."}`). It cleans and tokenizes the input text, calculates the total word count, and returns a deduplicated list of matching skills (such as Python, SQL, Java, and C)[cite: 5].

## How to run
​```
pip install fastapi uvicorn
uvicorn main:app --reload
​```
## Endpoint
POST /parse
<<<<<<< HEAD
( know Python. I also use SQL, and C.")
=======
### `POST /parse`
Parses the submitted CV text and returns its word count and matched skills.

**Request Body:**
```json
{
  "text": "Experienced developer skilled in Python, SQL, and C."
}
>>>>>>> 657fbbedd3c81256cc27d8396d8146f897573e38
