products = {
    "Ноутбук": {"price": 25000.00, "quantity": 5},
    "Смартфон": {"price": 12000.00, "quantity": 10},
    "Навушники": {"price": 1500.00, "quantity": 15},
    "Мишка": {"price": 800.00, "quantity": 20},
    "Клавіатура": {"price": 1800.00, "quantity": 12}
}
cart = {}
admin_login = "admin"
admin_password = "1234"

# Лямбда-функція форматує ціну до двох знаків після коми.
format_price = lambda price: f"{price:.2f}грн"


def show_catalog():
    print("\n--- КАТАЛОГ ТОВАРІВ ---")
    for name in sorted(products, key=lambda item: item):
        product = products[name]
        print(f"{name}: {format_price(product['price'])} | На складі: {product['quantity']} шт.")


def add_to_cart():
    show_catalog()
    name = input("\nВведіть назву товару: ").strip()
    if name not in products:
        print("Такого товару немає.")
        return
    try:
        amount = int(input("Введіть кількість: "))
    except ValueError:
        print("Кількість потрібно вводити цілим числом.")
        return
    if amount <= 0:
        print("Кількість має бути більшою за нуль.")
        return
    if cart.get(name, 0) + amount > products[name]["quantity"]:
        print("На складі недостатньо товару.")
        return
    cart[name] = cart.get(name, 0) + amount
    print(f"Додано до кошика: {name} — {amount} шт.")


def show_cart():
    print("\n--- ВАШ КОШИК ---")
    if not cart:
        print("Кошик порожній.")
        return
    total = 0
    for name, amount in cart.items():
        price = products[name]["price"]
        item_total = price * amount
        total += item_total
        print(f"{name}: {amount} шт. × {format_price(price)} = {format_price(item_total)}")
    print(f"Разом: {format_price(total)}")


def remove_from_cart():
    show_cart()
    if not cart:
        return
    name = input("\nВведіть назву товару для видалення: ").strip()
    if name not in cart:
        print("Цього товару немає в кошику.")
        return
    try:
        amount = int(input("Скільки одиниць видалити? "))
    except ValueError:
        print("Кількість потрібно вводити цілим числом.")
        return
    if amount <= 0:
        print("Кількість має бути більшою за нуль.")
    elif amount >= cart[name]:
        del cart[name]
        print("Товар повністю видалено з кошика.")
    else:
        cart[name] -= amount
        print(f"Видалено {amount} шт. товару {name}.")


def buy_cart():
    if not cart:
        print("Кошик порожній.")
        return
    total = sum(products[name]["price"] * amount for name, amount in cart.items())
    print(f"Сума покупки: {format_price(total)}")
    confirmation = input("Підтвердити покупку? (так/ні): ").strip().lower()
    if confirmation != "так":
        print("Покупку скасовано.")
        return
    for name, amount in cart.items():
        if amount > products[name]["quantity"]:
            print(f"Недостатньо товару на складі: {name}.")
            return
    for name, amount in cart.items():
        products[name]["quantity"] -= amount
    cart.clear()
    print("Покупку успішно оформлено. Дякуємо!")


def admin_panel():
    login = input("Логін адміністратора: ")
    password = input("Пароль адміністратора: ")
    if login != admin_login or password != admin_password:
        print("Неправильний логін або пароль.")
        return
    print("\n--- ЗАЛИШКИ НА СКЛАДІ ---")
    for name, product in products.items():
        print(f"{name}: {product['quantity']} шт.")
    low_stock = list(filter(lambda item: item[1]["quantity"] < 5, products.items()))
    if low_stock:
        print("\nУвага! Закінчуються товари:")
        for name, product in low_stock:
            print(f"- {name}: {product['quantity']} шт.")


def main():
    """Головна функція та точка входу програми."""
    while True:
        print("\n========== МІНІМАГАЗИН ==========")
        print("1 — Переглянути каталог")
        print("2 — Додати товар у кошик")
        print("3 — Переглянути кошик")
        print("4 — Видалити товар із кошика")
        print("5 — Купити товари з кошика")
        print("6 — Вхід адміністратора")
        print("0 — Вихід")
        choice = input("Оберіть дію: ").strip()
        if choice == "1":
            show_catalog()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            show_cart()
        elif choice == "4":
            remove_from_cart()
        elif choice == "5":
            buy_cart()
        elif choice == "6":
            admin_panel()
        elif choice == "0":
            print("Дякуємо за відвідування магазину!")
            break
        else:
            print("Невірний пункт меню. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
