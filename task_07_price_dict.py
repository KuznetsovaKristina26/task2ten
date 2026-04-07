# Задача 7: Прайс-лист материалов

prices = {
    "Кирпич": 12.50,
    "Цемент": 450.00,
    "Песок": 800.00,
    "Арматура": 48000.00,
    "Бетон": 4200.00
}

print("=" * 50)
print("ПРАЙС-ЛИСТ МАТЕРИАЛОВ")
print("=" * 50)
print("Начальный список:", prices)

prices["Доска"] = 1500.00
prices["Гвозди"] = 89.50
print("После добавления:", prices)

prices["Песок"] = prices["Песок"] * 1.10
print("После изменения цены песка (+10%):", prices["Песок"])

del prices["Цемент"]
print("После удаления цемента:", prices)

total = 0
for p in prices.values():
    total = total + p
average = total / len(prices)

print("Средняя цена:", round(average, 2))
print("=" * 50)
