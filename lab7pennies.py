# Name: Collin Welch
# Course: CS160 
# Date: 11/17/26
# Description: This program calculates how much money is earned if paid in pennies,
# doubling each work day, starting with 1

# These variables represent the number of days entered, the amount of 1 penny, and the total earnings
num_days = int(input('Enter number of days: '))
penny = 0.01
total_earnings = 0

# These print statements show the headings of the table
print('Day\tPennies')
print('---------------')

# This for loop prints the number days and pennies earned, doubling each day, for every day given,
# and calculates the total amount of pennies earned
for num_days in range(1, num_days + 1):

    print(f'{num_days}\t${penny}')
    total_earnings += penny
    penny *= 2

# This prints the total amount of money earned for the given days
print(f'The total salary for {num_days} days is: ${total_earnings:.2f}')