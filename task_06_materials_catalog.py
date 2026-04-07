# Задача 6: Каталог материалов

materials = ["Кирпич", "Цемент", "Песок", "Бетон", "Арматура"]

print("=" * 50)
print("КАТАЛОГ МАТЕРИАЛОВ")
print("=" * 50)
print("Начальный список:", materials)

print("Первый элемент:", materials[0])
print("Последний элемент:", materials[-1])
print("Средний элемент:", materials[2])

materials.append("Доска")
materials.append("Гвозди")
print("После добавления:", materials)

materials.pop(1)
print("После удаления второго элемента:", materials)

print("Итоговый список:", materials)
print("Длина списка:", len(materials))
print("=" * 50)
