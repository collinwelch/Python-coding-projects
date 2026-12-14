# Maximum function with user input
def maximum(arg1, arg2):
    print(arg1, arg2)
    if arg1 > arg2:
        return arg1
    elif arg1 < arg2:
        return arg2

def main(): 
    arg1 = input('Enter first argument: ')
    arg2 = input('Enter second argument: ')
    #maximum(arg1, arg2) 
    print(maximum(arg1, arg2))

main()