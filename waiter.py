from logger import Logger

class Waiter:
    def __init__(self, name: str):
        self.name = name

    def greet(self, customer):
        Logger.log(f"Waiter {self.name}: Welcome, {customer.name}!")

    def serve(self, customer, order):
        items = ", ".join([i for i, _ in order])
        Logger.log(f"Waiter {self.name} serves {items} to {customer.name}")

    def clean_table(self):
        Logger.log(f"Waiter {self.name} is cleaning the table")