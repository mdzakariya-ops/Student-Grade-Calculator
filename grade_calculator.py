SUBJECTS = ["English", "Mathematics", "Science", "Computer", "Social Studies"]


def calculate_grade(marks):
    """Validate five subject marks and calculate total, percentage, grade and status."""
    cleaned = {}
    for subject in SUBJECTS:
        value = marks.get(subject)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{subject} marks must be a number from 0 to 100")
        if value < 0 or value > 100 or int(value) != value:
            raise ValueError(f"{subject} marks must be a whole number from 0 to 100")
        cleaned[subject] = int(value)

    total = sum(cleaned.values())
    percentage = round(total / len(SUBJECTS), 2)
    status = "Fail" if any(mark < 33 for mark in cleaned.values()) else "Pass"

    if status == "Fail":
        grade = "F"
    elif percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 45:
        grade = "D"
    else:
        grade = "E"

    return {
        "marks": cleaned,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "status": status
    }
