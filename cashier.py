from logger import Logger

class Cashier:
    def __init__(self, name: str):
        self.name = name

    def process_payment(self, amount: float):
        Logger.log(f"Cashier {self.name} received ${amount:.2f} and issued a receipt")