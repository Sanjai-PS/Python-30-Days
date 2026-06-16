inventory = {
    'Apple' : 40,
    'Banana': 20,
    'Mango' : 60
}

add_item = int(input("How many items u wanna add: "))
for i in range(add_item):
    item = input("Enter the name of the item: ")
    price = int(input("Enter the price of the item: "))
    inventory[item] = price
print(inventory)    

remove_item = int(input("How many items u wanna remove: "))
for i in range(remove_item):
    item = input("Enter the name of the item: ")
    if item in inventory:
        del inventory[item]
    else:
        print("Item not found in inventory.")

update_item = int(input("How many items u wanna update: "))
for i in range(update_item):
    item = input("Enter the name of the item: ")
    if item in inventory:
        price = int(input("Enter the new price of the item: "))
        inventory[item] = price
    else:
        print("Item not found in inventory.")

print(f"""==========Final Inventory:==========
    {inventory}
    ===================================
    total_items: {len(inventory)}
    most_expensive_item: {max(inventory, key=inventory.get)}
    least_expensive_item: {min(inventory, key=inventory.get)}
    ===================================""")