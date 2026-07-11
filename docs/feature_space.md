# Student-Job Feature Space

## Student Features

| Feature | Type | Description |
|----------|------|-------------|
| student_id | Integer | Unique student identifier |
| name | String | Student name |
| domain | String | Primary domain (Python, AI, Java, etc.) |
| skill_score | Integer | Technical assessment score |
| aptitude_score | Integer | Aptitude test score |
| coding_score | Integer | Coding assessment score |
| experience | Integer | Years of experience |
| projects | Integer | Number of completed projects |
| certifications | Integer | Number of certifications |
| location | String | Preferred work location |
| skills | String | Technical skills |
| education | String | Qualification |

---

## Job Features

| Feature | Type | Description |
|----------|------|-------------|
| job_id | Integer | Unique Job ID |
| company | String | Company name |
| role | String | Job title |
| required_domain | String | Required domain |
| min_score | Integer | Minimum skill score |
| experience | Integer | Required experience |
| location | String | Job location |
| required_skills | String | Required technical skills |

---

## Matching Rules

| Student Feature | Job Feature | Weight |
|-----------------|------------|--------|
| Domain | Required Domain | 30% |
| Skill Score | Minimum Score | 25% |
| Skills | Required Skills | 20% |
| Experience | Experience | 15% |
| Location | Location | 10% |

Total Match Score = 100%