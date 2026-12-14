# Name: Collin Welch
# Course: CS160 
# Date: 9/24/26
# Description: This is a program that adjusts ingredients for cookies.

# Constants for the numbers of cookies, cups of sugar, butter, flour, in the original recipe 
COOKIES_RECIPE = 48.0
CUPS_RECIPE = 1.5 
BUTTER_RECIPE = 1
FLOUR_RECIPE = 2.75

# Get the number of cookies 
cookies = float(input('Enter the number of cookies: '))

# Calculate the cups of sugar, butter, and flour needed to make the cookies
sugar = cookies * CUPS_RECIPE / COOKIES_RECIPE
butter = cookies * BUTTER_RECIPE / COOKIES_RECIPE 
flour = cookies * FLOUR_RECIPE / COOKIES_RECIPE 

# Print the amount of butter, sugar, and flour needed to make the specified amount of cookies 
print(f'') # Adding a blank line 
print(f'To make', cookies, 'cookies you will need:')
print(f'{sugar:.2f}', 'cups of sugar')
print(f'{butter:.2f}', 'cups of butter')
print(f'{flour:.2f}', 'cups of flour')