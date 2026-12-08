# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

## Служебные функции хранилища
```python
def ensure_storage(path):
    '''создать файл с заголовком, если его ещё нет'''
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(",".join(HEADER)+"\n", encoding="utf-8")
```

```python
def load_students(path):
    '''прочитать все записи из CSV'''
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
```

```python
def save_students(path, students):
    '''перезаписать файл целиком'''
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)
```

## CRUD
```python
def add_student(path, student):
    '''добавление студента'''
    validate_student(student)
    students = load_students(path)
    students.append(student_from_dict(student))
    save_students(path, students)
```

```python
def list_students(path, sort_by=None):
    '''получить всех студентов'''
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Неизвестный параметр сортировки: {sort_by}")
        
    students = load_students(path)
    
    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])
    elif sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])
        
    return students
```

```python
def find_students(path, substr):
    '''поиск по подстроке в ФИО'''
    rows = load_students(path)
    substr = substr.lower()
    return [r for r in rows if substr in r["fio"].lower()]
```

```python
def remove_student(path, fio):
    '''удаление по ФИО'''
    rows = load_students(path)
    new_rows = [r for r in rows if r["fio"] != fio]
    deleted_count = len(rows) - len(new_rows)
    
    if deleted_count > 0:
        save_students(path, new_rows)
    return deleted_count
```

```python
def update_student(path, fio, **fields):
    '''обновление полей существующей записи'''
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
```

### 1. Добавление студентов (add)
```bash
python3 -m src.lab09.cli_students add --fio "Иванов Иван" --birthdate 2007-10-10 --group БИВТ-26-6-1 --gpa 4.3
python3 -m src.lab09.cli_students add --fio "Петрова Анна" --birthdate 2006-05-15 --group БИВТ-26-6-2 --gpa 4.9
python3 -m src.lab09.cli_students add --fio "Сидоров Максим" --birthdate 2007-02-20 --group БИВТ-26-6-1 --gpa 3.5
```
**Терминал:**
![](../../images/lab09/img2_1.png)
![](../../images/lab09/img2_2.png)
![](../../images/lab09/img2_3.png)

**Файл CSV:**


![](../../images/lab09/img2_4.png)


### 2. Вывод списка без сортировки и с сортировкой (list)
```bash
python3 -m src.lab09.cli_students list
python3 -m src.lab09.cli_students list --sort fio
python3 -m src.lab09.cli_students list --sort gpa
```
**Терминал:**
```text
Без сортировки:
```
![](../../images/lab09/img3_3.png)

```text
С сортировкой:
```
![](../../images/lab09/img3_1.png)
![](../../images/lab09/img3_2.png)


### 3. Поиск студента без учёта регистра (find)
```bash
python3 -m src.lab09.cli_students find --q "иван"
```
**Терминал:**
![](../../images/lab09/img4.png)


### 4. Удаление записи (remove)
```bash
python3 -m src.lab09.cli_students remove --fio "Сидоров Максим"
```
**Терминал:**
![](../../images/lab09/img6_1.png)

**Файл CSV:**


![](../../images/lab09/img6_2.png)


### 5. Обновление записи (update)
```bash
python3 -m src.lab09.cli_students update --fio "Иванов Иван" --gpa 4.8
```
**Терминал:**
![](../../images/lab09/img5_1.png)

**Файл CSV:**


![](../../images/lab09/img5_2.png)


### 6. Проверка валидации при неверном gpa
```bash
python3 -m src.lab09.cli_students add --fio "Иванов Иван" --birthdate 2007-01-01 --group БИВТ-26-6-1 --gpa 9.9
```
**Терминал:**
![](../../images/lab09/img7.png)


## Итоговый файл students.csv


![](../../images/lab09/img8.png)
