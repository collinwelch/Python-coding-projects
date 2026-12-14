books = [
    {
        'title': 'Les Miserables',
        'author': 'Victor Hugo',
        'year': 1862,
        'available': True
     },
     {
        'title': 'The Lord of the Rings: The Fellowship of the Ring',
        'author': 'J.R.R. Tolkien',
        'year': 1954,
        'available': False
     },
    {
        'title': 'War and Peace',
        'author': 'Leo Tolstoy',
        'year': 1862,
        'available': True
    }
]

def view_books():
    for book in books: 
        print(book['title'])


def book_menu():
    print('LIBRARY BOOK MANAGER:')
    print('')
    print('1. View all books')
    print('2. Add a book')
    print('3. Search for a book')
    print('4. Check out a book')
    print('5. Return a book')
    print('6. Exit')



def main():
    menu_choice = 0

    while menu_choice != 6:
        menu_choice = int(input('Enter a number: '))
        print('Your choice:', menu_choice)

main()