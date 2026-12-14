# Name: Collin Welch 
# Course: CS160 
# Date: 10/19/26
# Description: This program selects appropriate restaurant choices based on a group's dietary needs

# This asks for user's input on dietary needs
vegetarian = input('Is anyone vegetarian? Yes or No? ').lower()
vegan = input('Is anyone vegan? Yes or No? ').lower()
gluten_free = input('Is anyone gluten free? Yes or No? ').lower()

# These represent the restaurants to choose from 
joe = 'Joe\'s Gourmet Burgers'
main_st = 'Main Street Pizza Company'
corner = 'Corner Cafe'
mama = 'Mama\'s Fine Italian'
chef = 'The Chef\'s Kitchen'

# This determines what restaurants are available according to the group's dietary restrictions
if vegetarian == 'yes' and vegan == 'yes' and gluten_free == 'yes':
    print(corner + ', ' + chef)
elif vegetarian == 'yes' and vegan == 'yes' and gluten_free == 'no':
    print(corner + ', ' + chef)
elif vegetarian == 'yes' and vegan == 'no' and gluten_free == 'yes':
    print(main_st + ', ' + corner + ', ' + chef)
elif vegetarian == 'yes' and vegan == 'no' and gluten_free == 'no':
    print(main_st + ', ' + corner + ', ' + mama + ', ' + chef)
elif vegetarian == 'no' and vegan == 'yes' and gluten_free == 'no': 
    print(corner + ', ' + chef)
elif vegetarian == 'no' and vegan == 'yes' and gluten_free == 'yes':
    print(corner + ', ' + chef)
elif vegetarian == 'no' and vegan == 'no' and gluten_free == 'yes':
    print(main_st + ', ' + corner + ', ' + chef)
else: # If none of the restrictions (vegan, vegetarian, gluten free) are necessary
    print(joe + ', ' + main_st + ', ' + corner + ', ' + mama + ', ' + chef) 