from flask import Flask, jsonify, request
from database import init_db, get_db
from grade_calculator import calculate_grade

app = Flask(__name__)
init_db()


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "message": "Student Grade Calculator API is running"})


@app.get("/api/students")
def get_students():
    query = request.args.get("q", "").strip()
    db = get_db()
    if query:
        rows = db.execute(
            "SELECT * FROM students WHERE name LIKE ? OR roll_no LIKE ? ORDER BY id DESC",
            (f"%{query}%", f"%{query}%")
        ).fetchall()
    else:
        rows = db.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    db.close()
    return jsonify([dict(row) for row in rows])


@app.post("/api/students")
def add_student():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    roll_no = str(data.get("roll_no", "")).strip()
    marks = data.get("marks")

    if not name or not roll_no:
        return jsonify({"error": "name and roll_no are required"}), 400
    if not isinstance(marks, dict):
        return jsonify({"error": "marks must be an object with subject names and scores"}), 400

    try:
        result = calculate_grade(marks)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    db = get_db()
    try:
        cursor = db.execute(
            """INSERT INTO students
               (name, roll_no, english, mathematics, science, computer, social_studies,
                total, percentage, grade, status)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (name, roll_no, result["marks"]["English"], result["marks"]["Mathematics"],
             result["marks"]["Science"], result["marks"]["Computer"],
             result["marks"]["Social Studies"], result["total"], result["percentage"],
             result["grade"], result["status"])
        )
        db.commit()
        student_id = cursor.lastrowid
        student = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        return jsonify(dict(student)), 201
    except Exception as exc:
        db.rollback()
        if "UNIQUE constraint failed" in str(exc):
            return jsonify({"error": "roll_no already exists"}), 409
        return jsonify({"error": "Could not save student record"}), 500
    finally:
        db.close()


@app.get("/api/students/<int:student_id>")
def get_student(student_id):
    db = get_db()
    row = db.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    db.close()
    if row is None:
        return jsonify({"error": "student not found"}), 404
    return jsonify(dict(row))


@app.delete("/api/students/<int:student_id>")
def delete_student(student_id):
    db = get_db()
    cursor = db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    db.commit()
    db.close()
    if cursor.rowcount == 0:
        return jsonify({"error": "student not found"}), 404
    return jsonify({"message": "student deleted successfully"})


if __name__ == "__main__":
    app.run(debug=True)
