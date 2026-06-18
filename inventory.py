shoe_list = []


class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)

    def get_cost(self):
        return self.cost

    def get_quantity(self):
        return self.quantity

    def __str__(self):
        return (
            f"Country: {self.country}, "
            f"Code: {self.code}, "
            f"Product: {self.product}, "
            f"Cost: {self.cost}, "
            f"Quantity: {self.quantity}"
        )


def read_shoes_data():
    """Read shoe data from inventory.txt."""

    shoe_list.clear()

    try:
        with open("inventory.txt", "r") as file:
            next(file)

            for line in file:
                country, code, product, cost, quantity = (
                    line.strip().split(",")
                )

                shoe = Shoe(
                    country,
                    code,
                    product,
                    cost,
                    quantity
                )

                shoe_list.append(shoe)

    except FileNotFoundError:
        print("Inventory file not found.")

    except ValueError:
        print("Invalid data found in file.")


def update_inventory_file():
    """Update inventory.txt with current shoe data."""

    with open("inventory.txt", "w") as file:
        file.write(
            "Country,Code,Product,Cost,Quantity\n"
        )

        for shoe in shoe_list:
            file.write(
                f"{shoe.country},"
                f"{shoe.code},"
                f"{shoe.product},"
                f"{shoe.cost},"
                f"{shoe.quantity}\n"
            )


def capture_shoes():
    """Capture a new shoe and add it to the inventory."""

    country = input("Enter country: ")
    code = input("Enter shoe code: ")
    product = input("Enter product name: ")

    while True:
        try:
            cost = float(input("Enter cost: "))
            break

        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            quantity = int(input("Enter quantity: "))
            break

        except ValueError:
            print("Please enter a valid whole number.")

    shoe = Shoe(
        country,
        code,
        product,
        cost,
        quantity
    )

    shoe_list.append(shoe)

    update_inventory_file()

    print("Shoe successfully added.")


def view_all():
    """Display all shoes in the inventory."""

    for shoe in shoe_list:
        print(shoe)


def search_shoe():
    """Search for a shoe using its code."""

    search_code = input("Enter shoe code: ")

    for shoe in shoe_list:

        if shoe.code == search_code:

            print("\nShoe Found:")
            print(shoe)

            return shoe

    print("Shoe not found.")


def value_per_item():
    """Calculate and display the value of each shoe."""

    for shoe in shoe_list:

        value = shoe.get_cost() * shoe.get_quantity()

        print(
            f"{shoe.product} | "
            f"Cost: {shoe.cost} | "
            f"Quantity: {shoe.quantity} | "
            f"Value: {value}"
        )


def highest_qty():
    """Display the shoe with the highest quantity."""

    if not shoe_list:
        print("No shoes available.")
        return

    highest_shoe = shoe_list[0]

    for shoe in shoe_list:

        if shoe.quantity > highest_shoe.quantity:
            highest_shoe = shoe

    print("\nThis shoe is for sale:")
    print(highest_shoe)


def re_stock():
    """Find the shoe with the lowest quantity and restock it."""

    if not shoe_list:
        print("No shoes available.")
        return

    lowest_shoe = shoe_list[0]

    for shoe in shoe_list:

        if shoe.quantity < lowest_shoe.quantity:
            lowest_shoe = shoe

    print("\nShoe that needs restocking:")
    print(lowest_shoe)

    choice = input(
        "\nWould you like to restock this shoe? (yes/no): "
    ).lower()

    if choice == "yes":

        while True:

            try:
                amount = int(
                    input("How many shoes would you like to add? ")
                )

                lowest_shoe.quantity += amount

                update_inventory_file()

                print(
                    f"\nNew quantity for "
                    f"{lowest_shoe.product}: "
                    f"{lowest_shoe.quantity}"
                )

                print("inventory.txt has been updated.")

                break

            except ValueError:
                print("Please enter a valid whole number.")


read_shoes_data()

while True:

    print("\n===== NIKE INVENTORY MENU =====")
    print("1. Capture Shoe")
    print("2. View All Shoes")
    print("3. Restock Shoe")
    print("4. Search Shoe")
    print("5. Value Per Item")
    print("6. Highest Quantity")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        capture_shoes()

    elif choice == "2":
        view_all()

    elif choice == "3":
        re_stock()

    elif choice == "4":
        search_shoe()

    elif choice == "5":
        value_per_item()

    elif choice == "6":
        highest_qty()

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")