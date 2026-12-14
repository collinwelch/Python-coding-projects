# Name: Collin Welch
# Course: CS160
# Date: 12/7/26
# Description: This program simulates a basic calculator using a menu 

# The calculator module contains addition, subtraction, multiplication, and division operations
import calculator 

# This variable represents the number of times the calculator has run
num_of_calc = 0

# This function represents a menu with calculation options to select
def menu():
    print('   MENU   ')
    print('1) Addition')
    print('2) Subtraction')
    print('3) Multiplication')
    print('4) Division')
    print('5) Quit')
    print('')

# Defining the main function 
def main(num_of_calc):

    # This is asking the user to select one of the 5 menu options
    menu_choice = 0 
    while menu_choice != 5: 
        menu()
        menu_choice = str(input('Enter choice: '))

        # This runs when the user wishes to exit the calculator program, ending the program
        if menu_choice == '5':
            print('Exiting program...')
            print(f'\nYou performed {num_of_calc} calculations')
            break

        # Asking the user for number inputs
        num1 = int(input('Enter a first number: '))
        num2 = int(input('Enter a second number: '))
        print('')

        # The conditional statements represent various calculations based on the menu selection 
        # The calculator module is used for calculations and the output() function is used 
        if menu_choice == '1':
            result = calculator.add(num1, num2)
            operation = '+'
            output(num1, num2, menu_choice, result, operation)
            num_of_calc += 1
        elif menu_choice == '2':
            result = calculator.subtract(num1, num2)
            operation = '-'
            output(num1, num2, menu_choice, result, operation)
            num_of_calc += 1
        elif menu_choice == '3':
            result = calculator.multiply(num1, num2)
            operation = '*'
            output(num1, num2, menu_choice, result, operation)
            num_of_calc += 1
        elif menu_choice == '4':
            result = calculator.divide(num1, num2)
            operation = '/'
            output(num1, num2, menu_choice, result, operation)
            num_of_calc += 1

        input('Press enter to continue')
        print('')

# The output function shows the numbers given by user, the operation selected, and the result of the equation 
def output(num1, num2, menu_choice, result, operation):
    if menu_choice == '1':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif menu_choice == '2':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif menu_choice == '3':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    # The division output will output result with no decimal points if the remainder is 0,
    # Otherwise it will output result with decimal points
    elif menu_choice == '4':
        if num1 % num2 == 0:
            print(f'Answer: {num1} {operation} {num2} = {result:.0f}')
        else:
            print(f'Answer: {num1} {operation} {num2} = {result}')   

    print('----------------') 

main(num_of_calc)