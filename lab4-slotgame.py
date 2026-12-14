# Name: Collin Welch
# Course: CS160
# Date: 10/20/26
# Description: This program simulates a slot machine game 

import random

# Selection structure to select first fruit
fruit_number1 = random.randint(0, 3)
if fruit_number1 == 0:
    fruit1 = 'Orange'
elif fruit_number1 == 1:
    fruit1 = 'Lemon'
elif fruit_number1 == 2:
    fruit1 = 'Cherry'
elif fruit_number1 == 3:
    fruit1 = 'Wild'

# Selection structure to select second fruit
fruit_number2 = random.randint(0, 3)
if fruit_number2 == 0:
    fruit2 = 'Orange'
elif fruit_number2 == 1:
    fruit2 = 'Lemon'
elif fruit_number2 == 2:
    fruit2 = 'Cherry'
elif fruit_number2 == 3:
    fruit2 = 'Wild'

# Selection structure to select third fruit
fruit_number3 = random.randint(0, 3)
if fruit_number3 == 0:
    fruit3 = 'Orange'
elif fruit_number3 == 1:
    fruit3 = 'Lemon'
elif fruit_number3 == 2:
    fruit3 = 'Cherry'
elif fruit_number3 == 3:
    fruit3 = 'Wild'

# Selection structure to determine win or lose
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

# Selection structure to output win or lose
if isAWin == True: 
    print(fruit1 + ' ' + fruit2 + ' ' + fruit3 + ' ' + 'You won!')
else:
    print(fruit1 + ' ' + fruit2 + ' ' + fruit3 + ' ' + 'You lost.')