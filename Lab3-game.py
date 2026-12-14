# Name: Collin Welch
# Course: CS160
# Date: 10/8/2026
# Description: This is a program of a change counting game. 

# Constants for the values of penny, nickel, dime, and quarter 
PENNY_VALUE = 1 
NICKEL_VALUE = 5
DIME_VALUE = 10
QUARTER_VALUE = 25 

# Get number of pennies, nickels, dimes, and quarters from user 
penny_input = int(input('Enter the number of pennies: ')) * PENNY_VALUE
nickel_input = int(input('Enter the number of nickels: ')) * NICKEL_VALUE
dime_input = int(input('Enter the number of dimes: ')) * DIME_VALUE
quarter_input = int(input('Enter the number of quarters: ')) * QUARTER_VALUE

# Sum the value of all inputs to obtain total cent value
sum_of_all = penny_input + nickel_input + dime_input + quarter_input

# Selection structures to determine if more or less than a dollar, or exactly one dollar
if sum_of_all > 100:
    print('Sorry, the amount you entered was greater than one dollar.')
elif sum_of_all < 100:
    print('Sorry, the amount you entered was less than one dollar.') 
else:
    print('Congratulations!')
    print('The amount you entered was exactly one dollar!')
    print('You win the game!')