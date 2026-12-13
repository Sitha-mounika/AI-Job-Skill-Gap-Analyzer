# AI-Powered Job Skill Gap Analyzer

An AI-powered application that helps job seekers identify skill gaps between their resumes and job descriptions using Google Gemini AI.

## Features

- Job Description Analysis using Gemini AI.
- Resume PDF Upload and Text Extraction.
- AI-Based Candidate Skill Extraction.
- Skill Gap Analysis.
- Estimated Skill Match Percentage.
- Personalized Learning Roadmap.
- Interactive Dashboard with Charts.
- Analysis History using SQLite.
- Downloadable PDF Reports.

## Technologies Used

- Python
- Streamlit
- Google Gemini AI (LLM)
- SQLite
- Pandas
- Plotly
- PyMuPDF
- ReportLab

## How It Works

1. Enter a job description.
2. Analyze job requirements using Gemini AI.
3. Upload your resume in PDF format.
4. Extract candidate skills.
5. Compare job skills with candidate skills.
6. Identify matched and missing skills.
7. Calculate estimated skill coverage.
8. Generate a personalized learning roadmap.
9. Download the PDF analysis report.

## Installation

```bash
git clone https://github.com/Sitha-mounika/AI-Job-Skill-Gap-Analyzer.git
cd AI-Job-Skill-Gap-Analyzer
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Run the application:

```bash
streamlit run app.py
```

## Author

**Sitha Mounika**

GitHub: https://github.com/Sitha-mounika

## Project Objective

To help freshers and job seekers understand their skill gaps and improve their job readiness through AI-powered analysis and personalized learning recommendations.
