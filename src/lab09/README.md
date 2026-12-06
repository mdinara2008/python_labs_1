# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI
## Задание A - Реализовать функции хранилища и CRUD (group.py)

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
python3 -m src.lab09.cli_students add --fio "Ошибкин Тест" --birthdate 2007-01-01 --group БИВТ-26-6-1 --gpa 9.9
```
**Терминал:**
![](../../images/lab09/img7.png)


## Итоговый файл students.csv
![](../../images/lab09/img8.png)