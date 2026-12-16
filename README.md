
# Resume Matcher AI

An AI-powered resume matching system that helps match job candidates with suitable job postings.

## Features

- Synthetic candidate data generation
- Synthetic job posting generation
- Application outcome generation
- Reproducible datasets using a fixed random seed
- Automated testing with pytest

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       └── data_gen.py
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
├── requirements.txt
├── .env.example
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project folder:

```bash
cd resume-matcher-ai
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Generate Synthetic Data

Run:

```bash
python src/matcher/data_gen.py
```

Generated files:

- candidates.jsonl
- jobs.jsonl
- applications.jsonl

## Run Tests

```bash
python -m pytest -q
```

## Dataset Information

| Dataset | Records |
|---|---:|
| Candidates | 300 |
| Jobs | 60 |
| Applications | 1200 |

All datasets are generated synthetically using a fixed random seed of 42.

## Week 1 Progress

- [x] Repository initialized
- [x] Synthetic dataset generated
- [x] Reproducibility tests added
- [x] GitHub feature branch created