# Name: Collin Welch
# Course: CS160
# Date: 12/1/26
# Description: This program simulates a slot machine game, updated with functions

import random

# This main function runs get_fruit three times to get 3 fruits, 
# and it saves True or False to isAWin to determine win or lose with win_or_lose function, 
# and runs the output function
def main():
    fruit1 = get_fruit()
    fruit2 = get_fruit()
    fruit3 = get_fruit()
    isAWin = win_or_lose(fruit1, fruit2, fruit3)
    output(isAWin, fruit1, fruit2, fruit3)

# This function runs to get a fruit for the slot machine. Selects randomly using conditional statements and returns fruit
def get_fruit():
    fruit_number = random.randint(0, 3)
    if fruit_number == 0:
        fruit = 'Orange'
    elif fruit_number == 1:
        fruit = 'Lemon'
    elif fruit_number == 2:
        fruit = 'Cherry'
    elif fruit_number == 3:
        fruit = 'Wild'

    return fruit

# This function determines a win or lose based on what the fruits selected are. Returns isAWin as either True or False
def win_or_lose(fruit1, fruit2, fruit3):
    if (fruit1 == fruit2) and (fruit2 == fruit3):
        isAWin = True 
    else: 
        if (fruit1 == fruit2) and (fruit3 == 'Wild') or (fruit1 == 'Wild') and (fruit2 == fruit3) or (fruit1 == fruit3) and (fruit2 == 'Wild'):
            isAWin = True
        else:
            if (fruit1 == 'Wild') and (fruit2 == 'Wild') or (fruit2 == 'Wild') and (fruit3 == 'Wild') or (fruit1 == 'Wild') and (fruit3 == 'Wild'):
                isAWin = True 
            else: 
                isAWin = False

    return isAWin

# This function outputs the three fruits selected and whether it was a win or lose
def output(isAWin, fruit1, fruit2, fruit3):
    if isAWin == True: 
        print(f'{fruit1} {fruit2} {fruit3} - You won!')
    else:
        print(f'{fruit1} {fruit2} {fruit3} - You lost.')

# Call to main function 
main()