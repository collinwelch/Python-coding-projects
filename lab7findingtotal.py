# Collin Welch
# Course: CS160 
# Date: 11/19/26
# Description: This program asks a user for number of items and the price of the items and outputs a total cost

# These variables represent the total price and amount of items purchased
total = 0
item_count = 0

# These represents the number of items the user inputs
quantity = int(input('Enter the quantity of an item: '))

# This while loop runs as long as the user still wants to add items
# The user enters price for previously entered items
# The cost is found by multipliying quantity by the price 
# The total is found by accumulating the cost of each item 
# The item count is found by accumulating the quantity of items 
# The user is asked again for the quantity of items to enter
while quantity != -1:
    price = float(input('Enter the price of that item: '))
    cost = quantity * price
    total += cost
    item_count += quantity

    quantity = int(input('Enter the quantity of an item: '))

# This statement tells how much is owed for the number of items
print(f'You owe ${total:.2f} for those {item_count} items')