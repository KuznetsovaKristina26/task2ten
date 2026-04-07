# Задача 3: Конвертер температур

celsius = 25

fahrenheit = celsius * 9/5 + 32

if celsius <= 0:
    state = "Лёд"
elif celsius < 100:
    state = "Жидкость"
else:
    state = "Пар"

print("=" * 40)
print("КОНВЕРТЕР ТЕМПЕРАТУР")
print("=" * 40)
print("Температура:", celsius, "°C")
print("Температура:", round(fahrenheit, 2), "°F")
print("Состояние воды:", state)
print("=" * 40)
