# AI Resume Screening System

This project uses Natural Language Processing (NLP) to automatically
screen and rank resumes based on a job description.

## Technologies:
- Python
- TF-IDF Vectorization
- Cosine Similarity
- Scikit-learn
- Pandas

## Features:
- Reads multiple resumes
- Compares with job description
- Calculates similarity scores
- Ranks candidates automatically

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Add your job description in `job_description.txt`
2. Place resume files (`.txt` format) in the `resumes/` folder
3. Run the screener:

```bash
python resume_screener.py
```

## Output

The system will display a ranked list of resumes with similarity scores, where higher scores indicate better matches with the job description.
