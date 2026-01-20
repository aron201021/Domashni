class Wallet:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def add_money(self, amount):
        self.amount += amount
        print(f"Добавени са {amount} {self.currency}")

    def spend_money(self, amount):
        if amount <= self.amount:
            self.amount -= amount
            print(f"Похарчени са {amount} {self.currency}")
        else:
            print("Недостатъчен баланс!")

    def show_balance(self):
        print(f"Баланс: {self.amount} {self.currency}")

    # По желание – статичен метод за конвертиране
    @staticmethod
    def convert(amount, from_currency, to_currency):
        rates = {
            "BGN": 1,
            "EUR": 1.95,
            "USD": 1.80
        }

        return amount * rates[from_currency] / rates[to_currency]

wallet = Wallet(100, "BGN")
wallet.add_money(50)
wallet.spend_money(30)
wallet.show_balance()

converted = Wallet.convert(100, "BGN", "EUR")
print(converted)