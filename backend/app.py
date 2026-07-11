from flask import Flask, jsonify
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(__file__)

students = pd.read_csv(os.path.join(BASE_DIR, "..", "data", "students.csv"))
jobs = pd.read_csv(os.path.join(BASE_DIR, "..", "data", "jobs.csv"))


def calculate_match(student, job):
    score = 0

    if student["domain"] == job["required_domain"]:
        score += 40

    if student["skill_score"] >= job["min_score"]:
        score += 30

    if student["experience"] >= job["experience"]:
        score += 20

    if student["location"] == job["location"]:
        score += 10

    return score


@app.route("/api/match/<int:student_id>", methods=["GET"])
def get_matches(student_id):

    student = students[students["student_id"] == student_id]

    if student.empty:
        return jsonify({"error": "Student not found"}), 404

    student = student.iloc[0]

    matches = []

    for _, job in jobs.iterrows():

        score = calculate_match(student, job)

        # Recommendation based on score
        if score >= 80:
            recommendation = "Highly Recommended"
        elif score >= 60:
            recommendation = "Recommended"
        else:
            recommendation = "Can Apply"

        matches.append({
            "job_id": int(job["job_id"]),
            "company": job["company"],
            "role": job["role"],
            "match_score": score,
            "recommendation": recommendation
        })

    matches = sorted(matches, key=lambda x: x["match_score"], reverse=True)

    return jsonify({
        "student_id": student_id,
        "matches": matches[:3]
    })


if __name__ == "__main__":
    app.run(debug=True)