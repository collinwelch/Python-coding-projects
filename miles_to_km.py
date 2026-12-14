# Testing functions 

def main():
    kilometers = int(input('Enter number of kilometers: '))
    km_to_miles(kilometers)

def km_to_miles(kilometers):
    miles = kilometers * 0.6214
    print(f'{kilometers} kilometers is {miles:.2f} miles')

main()

#swoopdewoopdedoop