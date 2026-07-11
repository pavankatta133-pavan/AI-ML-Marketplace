import pandas as pd

students = pd.read_csv("../data/students.csv")
jobs = pd.read_csv("../data/jobs.csv")

print("Students Data")
print(students)

print("\nJobs Data")
print(jobs)