students = [
    {"name": "Alice", "marks": [80, 75, 90]},
    {"name": "Bob", "marks": [70, 60, 65]},
    {"name": "Charlie", "marks": [95, 85, 100]},
    {"name": "David", "marks": [60, 70, 80]}
]

def categorize_students(students):
    grade_map = {
        "A": {s["name"] for s in students if sum(s["marks"])/len(s["marks"]) >= 85},
        "B": {s["name"] for s in students if 70 <= sum(s["marks"])/len(s["marks"]) < 85},
        "C": {s["name"] for s in students if sum(s["marks"])/len(s["marks"]) < 70}
    }
    return grade_map
