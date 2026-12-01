
class SportsEquipment:
    def __init__(self, name, quantity, price, category):
        self.name = name
        self.quantity = quantity
        self.price = price
        self.category = category

    
    def display_details(self):
        print("Equipment Name:", self.name)
        print("Quantity:", self.quantity)
        print("Price: Rs.", self.price)
        print("Category:", self.category)
        print("------------------------")


class Inventory:
    def __init__(self):
        self.equipment_list = []

    
    def add_equipment(self, equipment):
        self.equipment_list.append(equipment)
        print("Equipment added successfully!")

    
    def display_inventory(self):
        if len(self.equipment_list) == 0:
            print("Inventory is empty.")
        else:
            print("\n SPORTS EQUIPMENT INVENTORY")
            print("==========================")
            for equipment in self.equipment_list:
                equipment.display_details()



inventory = Inventory()

while True:
    print("\n1. Add Equipment")
    print("2. Display Inventory")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter equipment name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        print("1. Indoor")
        print("2. Outdoor")
        category_choice = input("Select category: ")

        if category_choice == "1":
            category = "Indoor"
        elif category_choice == "2":
            category = "Outdoor"
        else:
            print("Invalid category!")
            continue

        equipment = SportsEquipment(name, quantity, price, category)
        inventory.add_equipment(equipment)

    elif choice == "2":
        inventory.display_inventory()

    elif choice == "3":
        print("Exiting Sports Equipment Management System.")
        break

    else:
        print("Invalid choice! Try again.")
