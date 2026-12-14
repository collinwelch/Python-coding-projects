player = input('Rock, paper, or scissors? ').lower()

import random 

choices = ['rock','paper','scissors',]
computer = random.choice(choices)

print('You:', player, '|','Computer:', computer)

if player == 'rock' and computer == 'scissors':
    print('You win!')
elif player == 'paper' and computer == 'rock':
    print('You win!')
elif player == 'scissors' and computer == 'paper':
    print('You win!')
elif player == computer: 
    print('Tie!')
elif player not in ['Rock','rock','Paper','paper','Scissors','scissors']: 
    print('Rejected! Please enter a valid input.')
else: 
    print('You lose!') 
