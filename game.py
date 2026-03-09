import gamefunctions

name = input("Enter your name: ")

gamefunctions.print_welcome(name, 30)

print("\nWelcome to the shop!")
gamefunctions.print_shop_menu("Potion", 5.5, "Sword", 25.0)

print("\nPurchase example:")
num, money = gamefunctions.purchase_item(5.5, 20, 3)
print("Items bought:", num)
print("Money remaining:", money)

print("\nA monster appears!")
monster = gamefunctions.new_random_monster()
print(monster["name"])
print(monster["description"])
