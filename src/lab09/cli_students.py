import argparse
import sys
from src.lab08.models import format_student
from src.lab09.group import add_student, list_students, find_students, remove_student, update_student


def main():
    parser = argparse.ArgumentParser(description="Управление базой студентов (CSV)")
    parser.add_argument("--db", default="data/lab09/students.csv", help="Путь к CSV-файлу")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_add = subparsers.add_parser("add", help="Добавить студента")
    p_add.add_argument("--fio", required=True, help="ФИО студента")
    p_add.add_argument("--birthdate", required=True, help="Дата рождения")
    p_add.add_argument("--group", required=True, help="Учебная группа")
    p_add.add_argument("--gpa", required=True, type=float, help="Средний балл")


    p_list = subparsers.add_parser("list", help="Вывести список студентов")
    p_list.add_argument("--sort", choices=["fio", "gpa"], default=None, help="Поле сортировки")


    p_find = subparsers.add_parser("find", help="Поиск по подстроке в ФИО")
    p_find.add_argument("--q", required=True, help="Подстрока для поиска")


    p_rem = subparsers.add_parser("remove", help="Удалить студента по ФИО")
    p_rem.add_argument("--fio", required=True, help="ФИО для удаления")


    p_upd = subparsers.add_parser("update", help="Обновить данные студента")
    p_upd.add_argument("--fio", required=True, help="ФИО студента для поиска")
    p_upd.add_argument("--birthdate", help="Новая дата рождения")
    p_upd.add_argument("--group", help="Новая группа")
    p_upd.add_argument("--gpa", type=float, help="Новый средний балл")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": args.gpa,
            }
            add_student(args.db, student)
            print(f"Студент {args.fio} успешно добавлен")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("Список студентов пуст")
            for s in students:
                print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if not students:
                print("Ничего не найдено")
            for s in students:
                print(format_student(s))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            fields = {}
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = args.gpa

            if not fields:
                print("Не указаны поля для обновления.", file=sys.stderr)
                sys.exit(1)

            if update_student(args.db, args.fio, **fields):
                print(f"Запись для {args.fio} обновлена.")
            else:
                print(f"Студент {args.fio} не найден.", file=sys.stderr)
                sys.exit(1)

    except (ValueError, KeyError) as e:
        print(f"Ошибка валидации: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
