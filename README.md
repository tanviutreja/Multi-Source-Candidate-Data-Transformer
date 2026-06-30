# Candidate Data Transformation Pipeline

A modular Python-based ETL (Extract, Transform, Load) pipeline that transforms candidate information from multiple data sources into a single canonical profile.

The project demonstrates data extraction, normalization, merging, validation, provenance tracking, confidence scoring, and configurable output projection.

---

## Features

- Extract candidate information from:
  - Structured ATS JSON
  - Unstructured Resume Text
- Canonical candidate schema using Pydantic
- Data normalization
  - Email
  - Phone (E.164)
  - Skills
- Intelligent merge strategy
- Provenance tracking
- Confidence scoring
- Validation module
- Runtime projection using JSON configuration
- Command Line Interface (CLI)
- Automated unit tests using pytest

---

# Project Structure

```
candidate-transformer/
│
├── confidence/
│   └── scorer.py
│
├── config/
│   └── default_config.json
│
├── extractors/
│   ├── ats_extractor.py
│   └── resume_extractor.py
│
├── input/
│   ├── ats.json
│   └── resume.txt
│
├── merger/
│   └── merge.py
│
├── models/
│   └── schema.py
│
├── normalizers/
│   ├── email.py
│   ├── phone.py
│   └── skills.py
│
├── output/
│   └── result.json
│
├── projection/
│   └── projector.py
│
├── validator/
│   └── validator.py
│
├── tests/
│   ├── test_ats.py
│   ├── test_resume.py
│   ├── test_merge.py
│   ├── test_projection.py
│   ├── test_validation.py
│   ├── test_confidence.py
│   └── test_schema.py
│
├── main.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Architecture

```
                 ATS JSON
                     │
                     ▼
             ATS Extractor
                     │
                     │
Resume TXT ─────► Resume Extractor
                     │
                     ▼
             Candidate Objects
                     │
                     ▼
              Data Normalization
                     │
                     ▼
                Merge Engine
                     │
                     ▼
          Provenance Tracking
                     │
                     ▼
           Confidence Scoring
                     │
                     ▼
               Validation
                     │
                     ▼
           Projection Engine
                     │
                     ▼
            output/result.json
```

---

# Installation

Clone the repository.

```bash
git clone <repository-url>
cd candidate-transformer
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate it.

Windows:

```bash
venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

# Running the Pipeline

```bash
python main.py \
    --ats input/ats.json \
    --resume input/resume.txt \
    --config config/default_config.json \
    --output output/result.json
```

For PowerShell:

```powershell
python main.py --ats input/ats.json --resume input/resume.txt --config config/default_config.json --output output/result.json
```

---

# Running Tests

Run all tests.

```bash
pytest
```

Run a single test.

```bash
pytest tests/test_merge.py
```

---

# Sample Output

```json
{
  "candidate_name": "Tanvi Utreja",
  "primary_email": "tanvi.utreja@gmail.com",
  "primary_phone": "+919876543210",
  "city": "Noida, India",
  "headline": "Software Engineer",
  "confidence": 1.0
}
```

---

# Merge Strategy

The merge engine combines candidate information from multiple sources using the following rules:

| Field | Strategy |
|--------|----------|
| Candidate ID | Prefer ATS |
| Name | Prefer ATS |
| Headline | Prefer ATS |
| Location | Prefer ATS |
| Email | Merge & remove duplicates |
| Phone | Merge & remove duplicates |
| Skills | Union of all unique skills |
| Experience | Combine |
| Education | Combine |

---

# Confidence Scoring

The overall confidence score is calculated based on profile completeness.

Fields contributing to the score include:

- Name
- Email
- Phone
- Location
- Skills
- Experience
- Education

The final confidence score ranges from **0.0 to 1.0**.

---

# Provenance Tracking

Each merged field stores metadata describing:

- Source (ATS / Resume)
- Merge method
- Field origin

This enables complete traceability of the transformed data.

---

# Projection Engine

The output format is fully configurable through a JSON configuration file.

Example:

```json
{
  "candidate_name": "full_name",
  "primary_email": "emails.0",
  "primary_phone": "phones.0"
}
```

No code changes are required to generate different output formats.

---

# Assumptions

- ATS data is trusted over resume data for structured fields.
- Resume follows a simple section-based format.
- Phone numbers are normalized to E.164.
- Duplicate skills are merged.

---

# Future Improvements

- Support additional data sources (LinkedIn, GitHub)
- AI-based resume parsing
- Better conflict resolution
- REST API
- Database integration
- Docker deployment
- CI/CD pipeline

---

# Technologies Used

- Python 3
- Pydantic
- Typer
- orjson
- pytest
- Regular Expressions

---

# Author

Tanvi Utreja