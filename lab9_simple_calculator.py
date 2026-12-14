# Name: Collin Welch
# Course: CS160
# Date: 12/4/26
# Description: This program simulates a basic calculator 

import calculator 

def main():
    num1 = int(input('Enter a first number: '))
    operation = input('Enter an operation (+, -, *, /): ')
    num2 = int(input('Enter a second number: '))

    if operation == '+':
        result = calculator.add(num1, num2)
        output(num1, num2, operation, result)
    elif operation == '-':
        result = calculator.subtract(num1, num2)
        output(num1, num2, operation, result)
    elif operation == '*':
        result = calculator.multiply(num1, num2)
        output(num1, num2, operation, result)
    elif operation == '/':
        result = calculator.divide(num1, num2)
        output(num1, num2, operation, result)

def output(num1, num2, operation, result):
    if operation == '+':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif operation == '-':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif operation == '*':
        print(f'Answer: {num1} {operation} {num2} = {result}')
    elif operation == '/':
        print(f'Answer: {num1} {operation} {num2} = {result}')    

main()
