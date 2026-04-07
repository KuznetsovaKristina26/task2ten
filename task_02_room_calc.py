# Задача 2: Расчёт параметров помещения

length = 6.5
width = 4.2
height = 2.8
price_per_m2 = 125

floor_area = length * width
wall_area = 2 * (length + width) * height
volume = length * width * height
paint_cost = wall_area * price_per_m2

print("=" * 40)
print("РАСЧЁТ ПАРАМЕТРОВ ПОМЕЩЕНИЯ")
print("=" * 40)
print("Длина:", length, "м")
print("Ширина:", width, "м")
print("Высота:", height, "м")
print("-" * 40)
print("Площадь пола:", round(floor_area, 2), "м²")
print("Площадь стен:", round(wall_area, 2), "м²")
print("Объём:", round(volume, 2), "м³")
print("Стоимость покраски:", round(paint_cost, 2), "руб")
print("=" * 40)
