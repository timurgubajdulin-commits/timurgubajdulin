import csv
import os

students = {
    "Иван": {"age": 20, "grades": [5, 4, 3]},
    "Аня": {"age": 19, "grades": [4, 4, 5]}
}


def show_menu():
    """Показать меню"""
    print("\n" + "=" * 50)
    print("СИСТЕМА УПРАВЛЕНИЯ СТУДЕНТАМИ")
    print("=" * 50)
    print("1. Добавить студента")
    print("2. Показать всех студентов")
    print("3. Найти студента по имени")
    print("4. Удалить студента")
    print("5. Добавить новую оценку студенту")
    print("6. Вывести студентов старше определённого возраста")
    print("7. Показать студентов с оценкой выше порога")
    print("8. Экспортировать в CSV")
    print("9. Импортировать из CSV")
    print("0. Выход")
    print("=" * 50)


def add_student():
    """Добавить студента"""
    try:
        name = input("Введите имя студента: ").strip()
        if not name:
            print("Имя не может быть пустым!")
            return

        if name in students:
            print("Студент с таким именем уже существует!")
            return

        age = int(input("Введите возраст студента: "))
        if age < 0 or age > 150:
            print("Некорректный возраст!")
            return

        grades_input = input("Введите оценки через запятую: ")
        grades = []
        if grades_input:
            grades = [int(grade.strip()) for grade in grades_input.split(',')]
            for grade in grades:
                if grade < 1 or grade > 5:
                    print("Оценки должны быть от 1 до 5!")
                    return

        students[name] = {"age": age, "grades": grades}
        print(f"Студент {name} успешно добавлен!")

    except ValueError:
        print("Ошибка ввода! Убедитесь, что возраст и оценки - целые числа.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


def show_all_students():
    """Показать всех студентов"""
    if not students:
        print("Список студентов пуст!")
        return

    print("\nСПИСОК ВСЕХ СТУДЕНТОВ:")
    print("-" * 40)
    for name, info in students.items():
        avg_grade = sum(info['grades']) / len(info['grades']) if info['grades'] else 0
        print(f"{name}: возраст {info['age']}, оценки {info['grades']}, средний балл: {avg_grade:.2f}")


def find_student():
    """Найти студента по имени"""
    name = input("Введите имя для поиска: ").strip()

    for student_name in students:
        if student_name.lower() == name.lower():
            info = students[student_name]
            avg_grade = sum(info['grades']) / len(info['grades']) if info['grades'] else 0
            print(f"Найден студент: {student_name}")
            print(f"Возраст: {info['age']}")
            print(f"Оценки: {info['grades']}")
            print(f"Средний балл: {avg_grade:.2f}")
            break
    else:
        print("Студент не найден!")


def delete_student():
    """Удалить студента"""
    name = input("Введите имя студента для удаления: ").strip()

    if name in students:
        del students[name]
        print(f"Студент {name} удален!")
    else:
        print("Студент не найден!")


def add_grade():
    """Добавить оценку студенту"""
    try:
        name = input("Введите имя студента: ").strip()

        if name not in students:
            print("Студент не найден!")
            return

        grade = int(input("Введите новую оценку (1-5): "))
        if grade < 1 or grade > 5:
            print("Оценка должна быть от 1 до 5!")
            return

        students[name]['grades'].append(grade)
        print(f"Оценка {grade} добавлена студенту {name}")

    except ValueError:
        print("Оценка должна быть числом!")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


def show_older_students():
    """Показать студентов старше возраста"""
    try:
        min_age = int(input("Введите минимальный возраст: "))

        found = False
        print(f"\nСтуденты старше {min_age} лет:")
        print("-" * 30)

        for name, info in students.items():
            if info['age'] > min_age:
                avg_grade = sum(info['grades']) / len(info['grades']) if info['grades'] else 0
                print(f"{name}: возраст {info['age']}, средний балл: {avg_grade:.2f}")
                found = True

        if not found:
            print("Студенты не найдены!")

    except ValueError:
        print("Возраст должен быть числом!")


def show_students_above_grade():
    """Показать студентов с оценкой выше порога"""
    try:
        min_grade = float(input("Введите минимальный средний балл: "))

        found = False
        print(f"\nСтуденты со средним баллом выше {min_grade}:")
        print("-" * 40)

        for name, info in students.items():
            if info['grades']:
                avg_grade = sum(info['grades']) / len(info['grades'])
                if avg_grade > min_grade:
                    print(f"{name}: возраст {info['age']}, средний балл: {avg_grade:.2f}")
                    found = True

        if not found:
            print("Студенты не найдены!")

    except ValueError:
        print("Балл должен быть числом!")


def export_to_csv():
    """Экспортировать в CSV"""
    try:
        filename = input("Введите имя файла для сохранения (без расширения): ").strip()
        if not filename:
            filename = "students"

        filename += ".csv"

        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=';')
            writer.writerow(['Имя', 'Возраст', 'Оценки'])

            for name, info in students.items():
                grades_str = ','.join(map(str, info['grades']))
                writer.writerow([name, info['age'], grades_str])

        print(f"Данные успешно экспортированы в файл {filename}")

    except PermissionError:
        print("Ошибка: нет прав для записи файла!")
    except Exception as e:
        print(f"Ошибка при экспорте: {e}")
    else:
        print("Экспорт завершен успешно!")
    finally:
        print("Операция экспорта завершена.")


def import_from_csv():
    """Импортировать из CSV"""
    try:
        filename = input("Введите имя файла для импорта: ").strip()
        if not filename.endswith('.csv'):
            filename += '.csv'

        if not os.path.exists(filename):
            print("Файл не найден!")
            return

        imported_count = 0
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.reader(file, delimiter=';')
            next(reader)  # Пропускаем заголовок

            for row in reader:
                if len(row) >= 3:
                    name = row[0].strip()
                    try:
                        age = int(row[1])
                        grades = [int(grade) for grade in row[2].split(',')] if row[2] else []

                        # Проверяем корректность данных
                        valid_grades = all(1 <= grade <= 5 for grade in grades)
                        if 0 <= age <= 150 and valid_grades:
                            students[name] = {"age": age, "grades": grades}
                            imported_count += 1

                    except ValueError:
                        continue

        print(f"Импортировано {imported_count} студентов")

    except FileNotFoundError:
        print("Файл не найден!")
    except PermissionError:
        print("Ошибка: нет прав для чтения файла!")
    except Exception as e:
        print(f"Ошибка при импорте: {e}")
    else:
        print("Импорт завершен успешно!")
    finally:
        print("Операция импорта завершена.")


def main():
    """Основная функция программы"""
    while True:
        show_menu()

        try:
            choice = input("Выберите действие (0-9): ").strip()

            if choice == '0':
                print("Выход из программы...")
                break
            elif choice == '1':
                add_student()
            elif choice == '2':
                show_all_students()
            elif choice == '3':
                find_student()
            elif choice == '4':
                delete_student()
            elif choice == '5':
                add_grade()
            elif choice == '6':
                show_older_students()
            elif choice == '7':
                show_students_above_grade()
            elif choice == '8':
                export_to_csv()
            elif choice == '9':
                import_from_csv()
            else:
                print("Неверный выбор! Попробуйте снова.")

        except KeyboardInterrupt:
            print("\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")


# Запуск программы
if __name__ == "__main__":
    main()