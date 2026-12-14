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
        'available': True
    },
    {
        'title': 'War and Peace',
        'author': 'Leo Tolstoy',
        'year': 1862,
        'available': True
    },
    {
        'title': 'Domesday Book',
        'author': 'unknown',
        'year': 1086,
        'available': True
    },
    {
        'title': 'The Tale of Genji',
        'author': 'Murasaki Shikibu',
        'year': 1010,
        'available': True
    },
    {
        'title': 'The Holy Bible',
        'author': 'multiple contributors',
        'year': 100,
        'available': True
    },
    {
        'title': 'The Pilgrim\'s Progress',
        'author': 'John Bunyan',
        'year': 1678,
        'available': True
    },
    {
        'title': 'Testament of Youth',
        'author': 'Vera Brittain',
        'year': 1933,
        'available': True
    }
]

def book_menu():
    print('LIBRARY BOOK MANAGER:')
    print('')
    print('1. View all books')
    print('2. View available books')
    print('3. Add a book')
    print('4. Search by title or author')
    print('5. Search by date')
    print('6. Check out a book')
    print('7. Return a book')
    print('8. Delete a book')
    print('9. Edit a book')
    print('10. Exit')

def view_all_books():
    for book in books: 
        print(book['title'] + ' - ' + book['author'])

def view_available_books():
    for book in books: 
        if book['available'] == True:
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
    search = input('Enter a title or author to search: ').lower()
    found = False

    for book in books: 
        if search in book['title'].lower():
            found = True
            print('Item found:', book['title'], '-', book['author'])
        elif search in book['author'].lower():
            found = True 
            print('Item found:', book['title'], '-', book['author'])

    if not found:
        print('Item not found')

def search_date():
    print('Enter a date range to search')
    year_start = int(input('From: '))
    year_end = int(input('To: '))
    print('')
    found = False

    for book in books:
        if book['year'] >= year_start and book['year'] <= year_end:
            found = True
            print(f"{book['title']} - {book['author']}")

    if not found: 
        print('No items found')

    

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

def delete_book():
    for book in books: 
        print(book['title'])
    print('')

    delete = input('Which book would you like to delete? Enter full title: ').lower()

    for book in books: 
        if book['title'].lower() == delete:
            books.remove(book)
            print('Item successfully deleted!')
            break

def edit_book():
    for book in books: 
        print(book['title'])
    print('')

    user_select_book = input('Which book would you like to edit? Enter full title: ').strip().lower()

    selected_book = None

    for book in books:
        if book['title'].lower() == user_select_book: 
            selected_book = book # saves matching book dictionary
            break

    if selected_book is None:
        print('Book not found')
        return
   
    select_option = input("Which option would you like to edit? Enter 'title', 'author', 'year', or 'availability': ").strip().lower()
    
    if select_option == 'title':
        new_title = input('What would you like to change the title to? ')
        selected_book['title'] = new_title
        print(f'The new title is: {selected_book['title']}')
    elif select_option == 'author':
        new_author = input('What would you like to change the author to? ')
        selected_book['author'] = new_author
        print(f'The new author is: {selected_book['author']}')
    elif select_option == 'year':
        new_year = int(input('What would you like to change the year to? '))
        selected_book['year'] = new_year
        print(f'The new year is: {selected_book['year']}')
    elif select_option == 'availability':
        new_availability = input('What would you like to change the availability status to? (yes/no) ').strip().lower()
        if new_availability == 'yes' or new_availability == 'y':
            selected_book['available'] = True 
            print(f'The new availability is: {selected_book['available']} ')
        elif new_availability == 'no' or new_availability == 'n':
            selected_book['available'] = False
            print(f'The new availability is: {selected_book['available']}')

def main():

    menu_choice = 0
    while menu_choice != 10:

        print('')
        book_menu()
        print('')
        menu_choice = int(input('What would you like to do? '))
        print('')

        if menu_choice == 1:
            view_all_books()
            print('--------------------')
        elif menu_choice == 2: 
            view_available_books()
            print('--------------------')
        elif menu_choice == 3:
            add_book()
            print('--------------------')
        elif menu_choice == 4:
            search_book()
            print('--------------------')
        elif menu_choice == 5: 
            search_date()
            print('--------------------')
        elif menu_choice == 6:
            check_out_book()
            print('--------------------')
        elif menu_choice == 7:
            return_book()
            print('--------------------')
        elif menu_choice == 8:
            delete_book()
            print('--------------------')
        elif menu_choice == 9:
            edit_book()
            print('--------------------')
        elif menu_choice < 1 or menu_choice > 11:
            print('Please choose a valid option')
            print('')
        elif menu_choice == 10:
            print('Have a nice day! Happy reading!')
            break

        input('Hit enter to continue') # Figure out how to make this disappear when entered?

main()


# Version 2.0
# Changes and additions to make: 
# - **An option to view available books
# - **Combine input for title and author on search for book 
# - **Allow user to edit and delete books 
# - **Allow user to search by date (range)
# - Line it up so titles and authors are aligned
# - Save who borrowed book, make list of borrowed/unavailable books
# - Save books to JSON file 