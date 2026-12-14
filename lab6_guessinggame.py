# Name: Collin Welch
# Course: CS160 
# Date: 11/9/26
# Description: This program simulates a number guessing game 

# Importing necessary modules to make text and response boxes, and to make computer choose random choice
import tkinter.messagebox
import tkinter.simpledialog
import random 

# Variable used to allow code to run when it is True, and variables to track number of games played and games won
play_again = 'yes'
games_played = 0
games_won = 0

# While the user still wants to play, the while loop will run
while play_again == 'yes':

# Increasing number of games played by 1 each time 
# Computer makes random choice of number between 1 and 10 
    games_played += 1 
    comp_num = range(1, 11)
    comp_choice = random.choice(comp_num)

# Player inputs his or her choice of number between 1 and 10
    player = tkinter.simpledialog.askinteger('Input', 'Pick a number between 1 and 10: ')
    while player < 1 or player > 10:
        print('Please type a valid number.')

# If the player's choice and computer's choice are the same, the player won and number of games won increases
# Otherwise, the player loses
    if player == comp_choice:
        tkinter.messagebox.showinfo('Won', 'You guessed correctly. You win.')
        games_won += 1
    else: 
        tkinter.messagebox.showinfo('Sorry!', f'Computer picked {comp_choice}. Nice try.')

# Asks if user wants to play again. If yes, the while loop runs again
    play_again = tkinter.simpledialog.askstring(' ', 'Do you want to play again? (yes/no)')

# This outputs the percentage of games won overall when the user is done playing
games_won_output = games_won / games_played
tkinter.messagebox.showinfo('Finish', f'Games won: {games_won_output:.0%}')