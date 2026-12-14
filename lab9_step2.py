# Name: Collin Welch
# Course: CS160
# Date: 12/7/26
# Description: This program simulates a basic calculator using a menu 

import calculator 

num_of_calc = 0

def menu():
    print('   MENU   ')
    print('1) Addition')
    print('2) Subtraction')
    print('3) Multiplication')
    print('4) Division')
    print('5) Quit')
    print('')

def main(num_of_calc):

    menu_choice = 0 

    while menu_choice != 5: 
        menu()
        menu_choice = str(input('Enter choice: '))

        if menu_choice == '5':
            print('Exiting program...')
            print(f'\nYou performed {num_of_calc} calculations')
            break

        num1 = int(input('Enter a first number: '))
        num2 = int(input('Enter a second number: '))
        print('')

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


def output(num1, num2, menu_choice, result, operation):
    if menu_choice == '1':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif menu_choice == '2':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif menu_choice == '3':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif menu_choice == '4':
        print(f'Answer: {num1} {operation} {num2} = {result}')   

    print('----------------') 

main(num_of_calc)