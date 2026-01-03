from collections import deque
from logger import Logger
from menu import Menu


class Cafe:
    def __init__(self, name: str, waiter, barista, cashier):
        self.name = name
        self.waiter = waiter
        self.barista = barista
        self.cashier = cashier
        self.menu = Menu()
        self.queue = deque()

    def add_customer(self, customer):
        self.queue.append(customer)

    def run_simulation(self):
        Logger.log(f"--- {self.name} is now OPEN ---")
        self.menu.show_menu()

        while self.queue:
            customer = self.queue.popleft()
            Logger.log(f"\n>>> NEXT CUSTOMER: {customer.name} <<<")

            customer.enter_cafe(self)
            self.waiter.greet(customer)
            order = customer.order_food(self.menu)
            total = sum(price for _, price in order)

            if customer.wallet < total:
                Logger.log(f"REJECTED: {customer.name} has insufficient funds!")
                customer.exit_cafe()
                continue

            order_possible = True
            for item, _ in order:
                if not self.barista.prepare_item(item, self.menu):
                    order_possible = False
                    break

            if order_possible:
                self.waiter.serve(customer, order)
                self.cashier.process_payment(total)
                customer.pay(total)

            customer.exit_cafe()
            self.waiter.clean_table()

        Logger.log(f"\n--- {self.name} is now CLOSED ---")
        self.barista.wash_dishes()