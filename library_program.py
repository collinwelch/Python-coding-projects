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

def book_menu():
    print('LIBRARY BOOK MANAGER:')
    print('')
    print('1. View all books')
    print('2. Add a book')
    print('3. Search for a book')
    print('4. Check out a book')
    print('5. Return a book')
    print('6. Exit')

def view_books():
    for book in books: 
        print(book['title'] + ' - ' + book['author'])

def add_book():
    title = input('Enter book title: ')
    author = input('Enter author name: ')
    year = int(input('Enter publication year: '))

    new_book = {
            'title': title,
            'author': author,
            'year': year,
            'available': True
        }
    
    books.append(new_book)
    print('')
    print(f'{title} added successfully!')

def search_book(): 
    search_title = input('Enter a title to search (hit "@" to search author): ').lower() # Figure out how to include title
    found = False                                                                        # and author in one input

    for book in books: 
        if search_title in book['title'].lower():
            found = True
            print('Item found:', book['title'])

    if search_title == '@':
        found = True
        search_author = input('Enter author: ').lower()
        for book in books:
            if search_author in book['author'].lower():
                found = True 
                print('Item found:', book['title'])

    if not found:
        print('Item not found')

def check_out_book():
    get_book = input('Enter a title to check out: ').lower()
    found = False

    for book in books:
        if get_book in book['title'].lower():
            found = True
            if book['available']:
                print(f"{book['title']} checked out successfully!")
                book['available'] = False
            else:
                found = True
                print('Sorry, this item is currently checked out')
            break

    if not found:
        print('Item not found')


def return_book():
    return_title = input('Enter a title to return: ').lower()
    found = False 

    for book in books: 
        if return_title in book['title'].lower():
            found = True 
            if not book['available']:
                book['available'] = True
                print(f'{book["title"]} returned successfully!')

    if not found: 
        print('Item not found')


def main():

    menu_choice = 0
    while menu_choice != 6:

        print('')
        book_menu()
        print('')
        menu_choice = int(input('What would you like to do? '))
        print('')

        if menu_choice == 1:
            view_books()
            print('--------------------')
        elif menu_choice == 2:
            add_book()
            print('--------------------')
        elif menu_choice == 3:
            search_book()
            print('--------------------')
        elif menu_choice == 4:
            check_out_book()
            print('--------------------')
        elif menu_choice == 5:
            return_book()
            print('--------------------')

        input('Hit enter to continue') # Figure out how to make this disappear when entered?

main()