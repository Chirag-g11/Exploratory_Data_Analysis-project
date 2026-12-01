# Task 2: Exploratory Data Analysis (Flask)

Upload any CSV and get an EDA report with 5 sections that match the task points.

## Setup (VS Code terminal)
```
python -m venv venv
venv\Scripts\activate        # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python make_sample_data.py   # optional, creates data/sample.csv
python app.py
```
Open http://127.0.0.1:5000

## Task point -> file
| Task point | File |
|---|---|
| Ask meaningful questions | eda/questions.py |
| Explore data structure | eda/structure.py |
| Trends, patterns, anomalies | eda/trends.py |
| Test hypotheses | eda/hypothesis.py |
| Detect data issues | eda/issues.py |
