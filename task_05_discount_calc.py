# Задача 5: Калькулятор скидки

price = 250
quantity = 30

total = price * quantity

if total < 1000:
    discount = 0
elif total <= 5000:
    discount = 5
else:
    discount = 10

discount_amount = total * discount / 100
final = total - discount_amount

print("=" * 50)
print("КАЛЬКУЛЯТОР СКИДКИ")
print("=" * 50)
print("Цена за единицу:", price, "руб")
print("Количество:", quantity, "шт")
print("Сумма покупки:", total, "руб")
print("Скидка:", discount, "% (", discount_amount, "руб)")
print("-" * 50)
print("ИТОГО К ОПЛАТЕ:", final, "руб")
print("=" * 50)
