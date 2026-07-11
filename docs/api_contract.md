# Matching API Contract

## Endpoint

GET /api/match/<student_id>

---

## Description

Returns the top 3 recommended jobs for a student.

---

## Request

GET /api/match/1

---

## Success Response

```json
{
  "student_id": 1,
  "matches": [
    {
      "job_id": 102,
      "company": "TCS",
      "role": "Python Developer",
      "match_score": 90,
      "recommendation": "Highly Recommended"
    }
  ]
}
```

---

## Error Response

```json
{
  "error": "Student not found"
}
```

Status Code

404