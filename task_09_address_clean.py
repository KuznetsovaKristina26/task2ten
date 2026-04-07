# Задача 9: Очистка адресов

addresses = [
    "  г. Москва, ул. Ленина, д. 10  ",
    "г.Казань,ул.Баумана,д.15",
    "  г. Санкт-Петербург, ул. Невский, д. 100  "
]

print("=" * 55)
print("ОЧИСТКА АДРЕСОВ")
print("=" * 55)

for i, addr in enumerate(addresses, 1):
    # Убираем пробелы в начале и конце
    addr = addr.strip()
    
    # Добавляем пробелы после точек
    addr = addr.replace("г.", "г. ")
    addr = addr.replace("ул.", "ул. ")
    addr = addr.replace("д.", "д. ")
    
    # Убираем лишние пробелы (двойные пробелы заменяем на одинарные)
    while "  " in addr:
        addr = addr.replace("  ", " ")
    
    # Убираем пробелы перед запятыми
    addr = addr.replace(" ,", ",")
    
    print("#" + str(i))
    print("  ДО: '" + addresses[i-1] + "'")
    print("  ПОСЛЕ: '" + addr + "'")

print("=" * 55)
