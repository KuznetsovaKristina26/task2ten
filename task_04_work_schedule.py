# Задача 4: Рабочий график

day_number = 3

if day_number == 1:
    day_name = "Понедельник"
elif day_number == 2:
    day_name = "Вторник"
elif day_number == 3:
    day_name = "Среда"
elif day_number == 4:
    day_name = "Четверг"
elif day_number == 5:
    day_name = "Пятница"
elif day_number == 6:
    day_name = "Суббота"
elif day_number == 7:
    day_name = "Воскресенье"
else:
    day_name = "Неверный номер"

if day_number in [1, 2, 3, 4, 5]:
    work_status = "Рабочий день"
    schedule = "8:00 - начало смены"
elif day_number in [6, 7]:
    work_status = "Выходной"
    schedule = "Отдых"
else:
    work_status = "Ошибка"
    schedule = "Некорректный номер"

print("=" * 40)
print("РАБОЧИЙ ГРАФИК")
print("=" * 40)
print("Номер дня:", day_number)
print("День недели:", day_name)
print("Статус:", work_status)
print("Режим:", schedule)
print("=" * 40)
