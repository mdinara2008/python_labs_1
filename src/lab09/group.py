import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(",".join(HEADER)+"\n", encoding="utf-8")


def load_students(path):
    ensure_storage(path)
    rows = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or list(reader.fieldnames) != list(HEADER):
            raise ValueError(f"Неверный заголовок CSV: {reader.fieldnames}")
            
        for row in reader:
            if None in row:
                raise ValueError(f"Есть лишние колонки в строке: {row}")
            row["gpa"] = float(row["gpa"])
            student = student_from_dict(row)
            rows.append(student)
    return rows


def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)


def list_students(path, sort_by=None):
    """Возвращает список всех студентов с опциональной сортировкой."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Неизвестный параметр сортировки: {sort_by}")
        
    students = load_students(path)
    
    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])
    elif sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])
        
    return students


def add_student(path, student):
    validate_student(student)
    students = load_students(path)
    students.append(student_from_dict(student))
    save_students(path, students)


def find_students(path, substr):
    rows = load_students(path)
    substr = substr.lower()
    return [r for r in rows if substr in r["fio"].lower()]


def remove_student(path, fio):
    rows = load_students(path)
    new_rows = [r for r in rows if r["fio"] != fio]
    deleted_count = len(rows) - len(new_rows)
    
    if deleted_count > 0:
        save_students(path, new_rows)
    return deleted_count


def update_student(path, fio, **fields):
    for key in fields:
        if key not in HEADER:
            raise KeyError(f"Неизвестное поле студента: {key}")
            
    rows = load_students(path)
    for i, r in enumerate(rows):
        if r["fio"] == fio:
            updated = dict(r)
            updated.update(fields)
            validate_student(updated)
            rows[i] = student_from_dict(updated)
            save_students(path, rows)
            return True
        
    return False