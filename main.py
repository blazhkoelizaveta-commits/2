from cafe import Cafe
from waiter import Waiter
from barista import Barista
from cashier import Cashier
from customer import Customer

if __name__ == "__main__":
    staff_waiter = Waiter("Maria")
    staff_barista = Barista("Roma")
    staff_cashier = Cashier("Alina")

    my_cafe = Cafe("Bazar Coffee", staff_waiter, staff_barista, staff_cashier)

    clients = [
        Customer("Kate"),
        Customer("Michael"),
        Customer("Alex"),
        Customer("Anna"),
        Customer("David")
    ]

    for c in clients:
        my_cafe.add_customer(c)

    my_cafe.run_simulation()