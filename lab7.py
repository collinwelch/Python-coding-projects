# Name: Collin Welch 
# Course: CS160 
# Date: 11/17/26
# Description: This program calculates how much money is earned if paid in pennies,
# incrementing by 1 each day, starting with 1

num_days = int(input('Enter number of days: '))
penny = 0.01
total_earnings = 0

print('Day\tPennies')
print('---------------')

for num_days in range(1, num_days + 1):

    print(f'{num_days}\t${penny}')
    total_earnings += penny
    penny *= 2

print(f'The total salary for {num_days} days is: ${total_earnings:.2f}')