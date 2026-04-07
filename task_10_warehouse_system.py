# Задача 10: Система учёта склада

warehouse = {
    "Кирпич": {"quantity": 5000, "price": 12.50, "min": 1000},
    "Цемент": {"quantity": 120, "price": 450.00, "min": 50},
    "Песок": {"quantity": 8, "price": 800.00, "min": 10},
    "Арматура": {"quantity": 30, "price": 48000.00, "min": 20},
    "Бетон": {"quantity": 45, "price": 4200.00, "min": 15}
}

print("=" * 65)
print("СИСТЕМА УЧЁТА СКЛАДА")
print("=" * 65)
print("Материал     Кол-во   Цена      Мин.     Стоимость")
print("-" * 65)

total_cost = 0
critical = []
most_expensive = ""
most_expensive_cost = 0

for name, data in warehouse.items():
    qty = data["quantity"]
    price = data["price"]
    min_qty = data["min"]
    cost = qty * price
    total_cost = total_cost + cost
    
    if cost > most_expensive_cost:
        most_expensive_cost = cost
        most_expensive = name
    
    if qty < min_qty:
        critical.append(name + ": " + str(qty) + " < " + str(min_qty))
    
    print(name + "       " + str(qty) + "       " + str(price) + "     " + str(min_qty) + "       " + str(cost))

print("-" * 65)
print("ОБЩАЯ СТОИМОСТЬ: " + str(total_cost) + " руб")
print("Самый дорогой: " + most_expensive + " (" + str(most_expensive_cost) + " руб)")

if critical:
    print("КРИТИЧЕСКИЕ ОСТАТКИ:")
    for c in critical:
        print("  - " + c)

print("=" * 65)
print("ВЫДАЧА МАТЕРИАЛА")
print("=" * 65)

material = "Цемент"
amount = 25

if warehouse[material]["quantity"] >= amount:
    old = warehouse[material]["quantity"]
    warehouse[material]["quantity"] = old - amount
    print("Выдано " + str(amount) + " единиц '" + material + "'")
    print("Остаток: " + str(old) + " → " + str(warehouse[material]["quantity"]))
else:
    print("Недостаточно материала!")

print("=" * 65)
