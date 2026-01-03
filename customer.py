import random
from logger import Logger
from gender_utils import detect_gender
from typing import Any

class Customer:
    def __init__(self, name: str, gender: str | None = None):
        self.name = name
        self.gender = gender if gender else detect_gender(name)
        self.wallet = random.randint(50, 250)

    def enter_cafe(self, cafe: Any):
        cafe_name = getattr(cafe, 'name', 'Cafe')
        Logger.log(f"{self.name} entered {cafe_name} (Budget: ${self.wallet})")

    def order_food(self, menu) -> list[tuple[str, float]]:
        order = menu.get_random_order()
        items_str = ", ".join([item for item, _ in order])
        Logger.log(f"{self.name} ordered: {items_str}")
        return order

    def pay(self, amount: float):
        self.wallet -= amount
        Logger.log(f"{self.name} paid ${amount:.2f}. Balance: ${self.wallet:.2f}")

    def exit_cafe(self):
        Logger.log(f"{self.name} left the cafe")