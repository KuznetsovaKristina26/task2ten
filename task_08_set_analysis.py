# Задача 8: Анализ заказов

supplier_1 = ["Кирпич", "Цемент", "Песок", "Бетон", "Доска"]
supplier_2 = ["Цемент", "Песок", "Арматура", "Гвозди", "Кирпич"]
supplier_3 = ["Кирпич", "Бетон", "Арматура", "Песок", "Шурупы"]

s1 = set(supplier_1)
s2 = set(supplier_2)
s3 = set(supplier_3)

print("=" * 55)
print("АНАЛИЗ МАТЕРИАЛОВ ПОДРЯДЧИКОВ")
print("=" * 55)
print("Подрядчик 1:", supplier_1)
print("Подрядчик 2:", supplier_2)
print("Подрядчик 3:", supplier_3)

all_unique = s1 | s2 | s3
print("Все уникальные:", sorted(all_unique))

common_all = s1 & s2 & s3
print("Общие для всех:", common_all)

only_first = s1 - s2 - s3
print("Только у первого:", only_first)

two_only = (s1 & s2) | (s1 & s3) | (s2 & s3) - common_all
print("Ровно у двух:", two_only)

print("=" * 55)
