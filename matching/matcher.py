import pandas as pd

students = pd.read_csv("../data/students.csv")
jobs = pd.read_csv("../data/jobs.csv")
def calculate_match(student, job):
    score = 0

    # Domain Match (30%)
    if student["domain"] == job["required_domain"]:
        score += 30

    # Skill Score (25%)
    if student["skill_score"] >= job["min_score"]:
        score += 25

    # Experience Match (15%)
    if student["experience"] >= job["experience"]:
        score += 15

    # Location Match (10%)
    if student["location"] == job["location"]:
        score += 10

    # Skills Match (20%)
    student_skills = set(skill.strip().lower() for skill in student["skills"].split(","))
    job_skills = set(skill.strip().lower() for skill in job["required_skills"].split(","))

    common_skills = student_skills.intersection(job_skills)

    if len(job_skills) > 0:
        score += (len(common_skills) / len(job_skills)) * 20

    return round(score, 2)
for _, student in students.iterrows():

    print("\n" + "=" * 50)
    print(f"Student: {student['name']}")
    print("=" * 50)

    matches = []

    for _, job in jobs.iterrows():

        match_score = calculate_match(student, job)

        matches.append({
            "Company": job["company"],
            "Role": job["role"],
            "Score": match_score
        })

    matches = sorted(matches, key=lambda x: x["Score"], reverse=True)

    print("\nTop 3 Recommended Jobs")

    for match in matches[:3]:
        print(
            f"{match['Company']} | "
            f"{match['Role']} | "
            f"Match Score: {match['Score']}%"
        )
        