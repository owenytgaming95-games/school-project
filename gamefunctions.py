"""
File: gamefunctions.py
Author: Owen Myers
Date: 03/08/2026
Description:
This file contains four functions:
1. purchase_item() - Calculates how many items can be purchased
   and how much money remains.
2. new_random_monster() - Generates and returns a random monster
   as a dictionary with stats and description.
3. print_welcome() - Prints a centered welcome message.
4. print_shop_menu() - Prints a formatted shop menu with two items.

Each function is demonstrated three times at the bottom of the file.
"""

import random


def purchase_item(itemPrice, startingMoney, quantityToPurchase=1):
    """
    Calculates how many items can be purchased based on the item price,
    available money, and desired quantity. Returns the quantity bought
    and the remaining money.
    """
    max_affordable = startingMoney // itemPrice
    quantity_bought = min(quantityToPurchase, max_affordable)
    money_remaining = startingMoney - (quantity_bought * itemPrice)
    return quantity_bought, money_remaining


def new_random_monster():
    """
    Generates a random monster and returns a dictionary containing
    the monster's name, description, health, power, and money.
    """
    monster_type = random.choice(["goblin", "vulture", "troll"])

    if monster_type == "goblin":
        health = random.randint(15, 30)
        power = random.randint(5, 10)
        money = random.randint(10, 50)
        name = "A goblin"
        description = "This is a lone goblin. When it notices you, it rushes at you quickly with a sharp dagger drawn."

    elif monster_type == "vulture":
        health = random.randint(1, 5)
        power = random.randint(1, 4)
        money = random.randint(200, 1500)
        name = "Vulture"
        description = (
            "You discover a vulture eating the remains of two orcs that appear to have killed each other. "
            "They were carrying a chest that contains a small treasure horde. You will need to scare off "
            "the vulture before you can take the treasure."
        )

    else:
        health = random.randint(40, 80)
        power = random.randint(10, 20)
        money = random.randint(50, 200)
        name = "A troll"
        description = "A massive troll blocks your path. It growls deeply and swings a heavy wooden club."

    return {
        "name": name,
        "description": description,
        "health": health,
        "power": power,
        "money": money
    }


def print_welcome(name, width):
    """
    Prints a centered welcome message for the given name within
    the specified width.
    """
    message = f"Hello, {name}!"
    print(f"{message:^{width}}")


def print_shop_menu(item1Name, item1Price, item2Name, item2Price):
    """
    Prints a formatted shop menu displaying two items and their prices.
    Item names are left-aligned within 12 characters.
    Prices are right-aligned within 8 characters, formatted with
    two decimal places and a dollar sign.
    """
    border = "/----------------------\\"
    bottom = "\\----------------------/"

    line1 = f"| {item1Name:<12} ${item1Price:>7.2f} |"
    line2 = f"| {item2Name:<12} ${item2Price:>7.2f} |"

    print(border)
    print(line1)
    print(line2)
    print(bottom)


def test_functions():
    """Runs demonstration tests for all functions."""

    print("Purchase test 1 (can afford all):")
    num, leftover = purchase_item(123, 1000, 3)
    print(num)
    print(leftover)

    print("\nPurchase test 2 (cannot afford all requested):")
    num, leftover = purchase_item(123, 201, 3)
    print(num)
    print(leftover)

    print("\nPurchase test 3 (default quantity works):")
    num, leftover = purchase_item(341, 2112)
    print(num)
    print(leftover)

    print("\nMonster test 1:")
    monster1 = new_random_monster()
    print(monster1)

    print("\nMonster test 2:")
    monster2 = new_random_monster()
    print(monster2)

    print("\nMonster test 3:")
    monster3 = new_random_monster()
    print(monster3)

    print("\nWelcome test 1:")
    print_welcome("Jeff", 20)

    print("\nWelcome test 2:")
    print_welcome("Audrey", 30)

    print("\nWelcome test 3:")
    print_welcome("Christopher", 40)

    print("\nShop menu test 1:")
    print_shop_menu("Apple", 31, "Pear", 1.234)

    print("\nShop menu test 2:")
    print_shop_menu("Egg", 0.23, "Bag of Oats", 12.34)

    print("\nShop menu test 3:")
    print_shop_menu("Sword", 150, "Shield", 89.9)


if __name__ == "__main__":
    test_functions()
