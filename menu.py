import random
from logger import Logger

class Menu:
    def __init__(self):
        self.items = {
            "Latte": 70.0,
            "Cappuccino": 65.0,
            "Espresso": 50.0,
            "Tea": 40.0,
            "Cheesecake": 80.0
        }
        self.stock = {"Coffee": 5, "Milk": 3, "Cake": 2}

    def show_menu(self):
        Logger.log("Menu:")
        for i, (item, price) in enumerate(self.items.items(), 1):
            Logger.log(f"  {i}. {item} - ${price:.2f}")

    def get_random_order(self):
        all_items = list(self.items.items())
        count = random.randint(1, 2)
        return random.sample(all_items, count)