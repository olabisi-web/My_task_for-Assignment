# Modify Tuple Indirectly
# Ask the user to enter three item

item_1 = input("shopping list 1:")
item_2 = input("shopping list 2:")
item_3 = input("shopping list 3:")
shopping_list = item_1, item_2, item_3
print(shopping_list)
item = list(shopping_list)
item_4 = input("shopping list 4 to add:")
item_5 = input("shopping list 5 to add:")
item.append(item_4)
item.append(item_5)
shopping_list = tuple(item)
print(shopping_list)
print("|" .join(shopping_list))