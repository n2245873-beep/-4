class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - {self.price:.2f} грн (Залишок: {self.quantity})"


class Shop:
    def __init__(self):
        self.products = [
            Product("Ноутбук", 25000, 5),
            Product("Смартфон", 12000, 10),
            Product("Навушники", 1500, 15),
            Product("Мишка", 800, 20),
            Product("Клавіатура", 1800, 12)
        ]
        self.cart = []

    def show_products(self):
        print("\n===== КАТАЛОГ ТОВАРІВ =====")
        for i, product in enumerate(self.products, 1):
            print(f"{i}. {product}")

    def add_to_cart(self):
        self.show_products()
        try:
            number = int(input("\nВведіть номер товару: "))
            if number < 1 or number > len(self.products):
                print("Неправильний номер!")
                return

            product = self.products[number - 1]
            if product.quantity <= 0:
                print("Товару немає в наявності!")
                return

            amount = int(input("Введіть кількість: "))
            if amount <= 0:
                print("Кількість повинна бути більшою за 0!")
                return

            cart_amount = sum(
                item["quantity"] for item in self.cart
                if item["product"] == product
            )
            if amount + cart_amount > product.quantity:
                print("Недостатньо товару на складі!")
                return

            for item in self.cart:
                if item["product"] == product:
                    item["quantity"] += amount
                    print("Кількість товару оновлено!")
                    return

            self.cart.append({"product": product, "quantity": amount})
            print("Товар додано до кошика!")

        except ValueError:
            print("Введіть правильне число!")

    def show_cart(self):
        print("\n===== КОШИК =====")
        if not self.cart:
            print("Кошик порожній!")
            return

        total = 0
        for i, item in enumerate(self.cart, 1):
            product = item["product"]
            quantity = item["quantity"]
            cost = product.price * quantity
            total += cost
            print(f"{i}. {product.name} | {quantity} шт. | {cost:.2f} грн")

        print(f"Загальна сума: {total:.2f} грн")

    def remove_from_cart(self):
        self.show_cart()
        if not self.cart:
            return

        try:
            number = int(input("\nВведіть номер товару для видалення: "))
            if 1 <= number <= len(self.cart):
                self.cart.pop(number - 1)
                print("Товар видалено з кошика!")
            else:
                print("Неправильний номер!")
        except ValueError:
            print("Введіть число!")

    def buy_products(self):
        if not self.cart:
            print("Кошик порожній!")
            return

        self.show_cart()
        confirm = input("\nПідтвердити покупку? (так/ні): ").lower()
        if confirm != "так":
            print("Покупку скасовано!")
            return

        # Повторна перевірка залишків перед покупкою
        for item in self.cart:
            if item["quantity"] > item["product"].quantity:
                print(f"Недостатньо товару: {item['product'].name}")
                return

        for item in self.cart:
            item["product"].quantity -= item["quantity"]

        total = sum(
            item["product"].price * item["quantity"]
            for item in self.cart
        )
        print("\nПокупку успішно здійснено!")
        print(f"До сплати: {total:.2f} грн")
        self.cart.clear()

    def admin_panel(self):
        password = input("Введіть пароль адміністратора: ")
        if password != "1234":
            print("Неправильний пароль!")
            return

        print("\n===== ПАНЕЛЬ АДМІНІСТРАТОРА =====")
        sorted_products = sorted(
            self.products,
            key=lambda product: product.name
        )
        for product in sorted_products:
            print(product)

        total_quantity = sum(product.quantity for product in self.products)
        print(f"\nУсього товарів на складі: {total_quantity}")


def main():
    shop = Shop()

    while True:
        print("\n========== МІНІМАГАЗИН ==========")
        print("1. Переглянути каталог")
        print("2. Додати товар у кошик")
        print("3. Переглянути кошик")
        print("4. Видалити товар з кошика")
        print("5. Купити товари")
        print("6. Увійти як адміністратор")
        print("0. Вийти")

        choice = input("\nВаш вибір: ")

        if choice == "1":
            shop.show_products()
        elif choice == "2":
            shop.add_to_cart()
        elif choice == "3":
            shop.show_cart()
        elif choice == "4":
            shop.remove_from_cart()
        elif choice == "5":
            shop.buy_products()
        elif choice == "6":
            shop.admin_panel()
        elif choice == "0":
            print("Дякуємо за покупку!")
            break
        else:
            print("Невідома команда!")


if __name__ == "__main__":
    main()
