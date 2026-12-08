# Student Grade Calculator — Backend

A backend-only REST API built with Python, Flask and SQLite. It accepts student details and marks, calculates total/percentage/grade/pass-fail status, and stores student records in a database.

## Backend features
- REST API using Flask
- SQLite database for student records
- Input validation (marks must be whole numbers from 0 to 100)
- Automatic total, percentage, grade and pass/fail calculation
- Add, list, search, view and delete student records
- Duplicate roll-number protection

## Technologies
- Python
- Flask
- SQLite

## Run locally

1. Install Python 3.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the server:

   ```bash
   python app.py
   ```

The API runs at `http://127.0.0.1:5000`.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check API status |
| GET | `/api/students` | Get all students |
| GET | `/api/students?q=Ali` | Search by name or roll number |
| POST | `/api/students` | Add a student and calculate result |
| GET | `/api/students/1` | Get one student by ID |
| DELETE | `/api/students/1` | Delete a student by ID |

## Example POST request

Send a POST request to `http://127.0.0.1:5000/api/students` with header `Content-Type: application/json` and this JSON body:

```json
{
  "name": "Aman Kumar",
  "roll_no": "STU101",
  "marks": {
    "English": 78,
    "Mathematics": 85,
    "Science": 72,
    "Computer": 90,
    "Social Studies": 80
  }
}
```

The API response includes the saved student record, total, percentage, grade and pass/fail status.

## Grading rules used in this demo

A student fails if any subject mark is below 33. Otherwise:
- 90–100: A+
- 80–89: A
- 70–79: B
- 60–69: C
- 45–59: D
- Below 45: E

These are sample project rules; an institution can change them as required.

## GitHub upload

Create a new GitHub repository named `student-grade-calculator-backend`, then upload the files and folders from this project. Do not upload the generated `students.db` file.

## Project scope

This repository contains only the backend and database logic. It does not include HTML, CSS or JavaScript frontend files. Use Postman or Thunder Client to demonstrate the API during your presentation.
