# Name: Collin Welch
# Course: CS160
# Date: 12/4/2026
# Description: This program demonstrates a calculator, adding 2 numbers and asking the user to give the correct sum

# Import random module to generate random number, and import calculator module to perform the addition 
import random 
import calculator

def main():
    # This randomly generates 2 numbers for the addition problem and displays the problem
    num1 = random.randint(1,10)
    num2 = random.randint(1,10)
    print(f'{num1} + {num2} = ?')

    # This calculates the correct sum using the 'add()' function from the calculator module
    sum = calculator.add(num1, num2)
    # This asks the user to input the answer
    user_answer = int(input('Enter sum: '))

    # If the correct sum and the user answer are equivalent, it will print "Correct..."
    # Otherwise, it will print "Incorrect..."
    if sum == user_answer:
        print(f'Correct, the answer is {sum}')
    else:
        print(f'Incorrect, the answer is {sum}')

main()