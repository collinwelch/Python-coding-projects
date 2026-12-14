import random 
import calculator

def main():
    num1 = random.randint(1,10)
    num2 = random.randint(1,10)
    print(f'{num1} + {num2} = ?')
    sum = calculator.add(num1, num2)
    user_answer = int(input('Enter sum: '))
    if sum == user_answer:
        print(f'Correct, the answer is {sum}')
    else:
        print(f'Incorrect, the answer is {sum}')

main()