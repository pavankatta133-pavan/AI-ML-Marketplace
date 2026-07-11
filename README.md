# AI-ML Marketplace - Student Job Matching System

## Overview

This project is developed as part of the **PlaceMux Phase 2 - AI/ML Engineer Task**.

The system recommends suitable jobs to students based on their assessment performance and technical profile.

---

## Features

- Student profile management
- Job profile management
- Rule-based AI matching
- Skill-based recommendation
- REST API using Flask
- JSON response for backend integration

---

## Technologies Used

- Python 3.12
- Flask
- Pandas
- NumPy
- Scikit-learn

---

## Project Structure

AI_ML_MARCKETPLACE

├── backend
│ └── app.py

├── matching
│ ├── matcher.py
│ └── test_data.py

├── data
│ ├── students.csv
│ └── jobs.csv

├── docs
│ ├── feature_space.md
│ └── api_contract.md

├── models

├── requirements.txt

└── README.md

---

## Installation

Create virtual environment

```bash
python -m venv myenv
```

Activate

```bash
myenv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

---

## Run Matching Engine

```bash
cd matching
python matcher.py
```

---

## Run Flask API

```bash
cd backend
python app.py
```

---

## API Endpoint

GET

```
/api/match/<student_id>
```

Example

```
http://127.0.0.1:5000/api/match/1
```

---

## Matching Criteria

| Feature | Weight |
|----------|---------|
| Domain | 30% |
| Skill Score | 25% |
| Skills | 20% |
| Experience | 15% |
| Location | 10% |

---

## Future Improvements

- Machine Learning recommendation model
- Resume parsing
- Company dashboard
- Authentication
- Database integration
- Deployment on cloud

---

## Author

Pavan Siva

AI/ML Engineer

PlaceMux Phase 2 Internship