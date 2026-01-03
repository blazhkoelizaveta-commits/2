from logger import Logger


class Barista:
    def __init__(self, name: str):
        self.name = name
        self.dirty_cups_stack = []

    def prepare_item(self, item: str, menu_obj) -> bool:
        if "Latte" in item or "Cappuccino" in item:
            if menu_obj.stock["Milk"] <= 0:
                Logger.log(f"Barista {self.name}: Out of milk for {item}!")
                return False
            menu_obj.stock["Milk"] -= 1

        if "Cheesecake" in item:
            if menu_obj.stock["Cake"] <= 0:
                Logger.log(f"Barista {self.name}: Out of cake!")
                return False
            menu_obj.stock["Cake"] -= 1
        else:
            if menu_obj.stock["Coffee"] <= 0:
                Logger.log(f"Barista {self.name}: Out of coffee beans!")
                return False
            menu_obj.stock["Coffee"] -= 1

        Logger.log(f"Barista {self.name} is preparing {item}...")
        self.dirty_cups_stack.append(f"dirty cup/plate from {item}")
        return True

    def wash_dishes(self):
        Logger.log("\n--- CLEANING PROCESS (STACK LIFO) ---")
        while self.dirty_cups_stack:
            dish = self.dirty_cups_stack.pop()
            Logger.log(f"Washing {dish}")