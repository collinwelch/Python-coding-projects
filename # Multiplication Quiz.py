# Multiplication Quiz

number1 = int(input('Enter a number: '))
number2 = int(input('Enter a number: '))
multiplied = int(input(f'Multiply {number1} by {number2}:'))
wins = 0
rounds = 0

if multiplied == number1 * number2:
    print('You won!')
    wins += 1
    rounds += 1

while rounds < 6: 
    if multiplied == number1 * number2:
        print('You won!')
        wins += 1
        rounds +=1
    else: 
        print('You lost!')
        rounds += 1

