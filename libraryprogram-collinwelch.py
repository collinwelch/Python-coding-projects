# The following Python code simulates a library program that users can interact with using a menu program 
# Users can view books, search for books, add books, delete books, edit book information, and more. 

# The following program is written entirely in Python, although author plans to update it 
# by implementing SQLite concepts to simulate a functional database that can be permanently changed. 

# by Collin Welch
# 12/14/26

books = [ # The following dictionary represents a number of books hardcoded within the library program
          # Includes title, author, date, publishing year, and whether it is available within the program or not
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

def book_menu():  # This function is for a menu that includes all the functions users can interact with in the program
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

def view_all_books():  # The view_all_books() function prints the title and author of all the books in the program 
    for book in books: # by looping for all the books in the dictionary
        print(book['title'] + ' - ' + book['author'])

def view_available_books(): # Prints the title and author of all books in the program that are available to check out
    for book in books: 
        if book['available'] == True:
            print(book['title'] + ' - ' + book['author'])
            

def add_book(): # Asks user for book title, author, etc., and creates a new book added to the dictionary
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

def search_book(): # Prompts the user for an author or title to search to see if contained in dictionary
    search = input('Enter a title or author to search: ').lower() # .lower() method is used to nullify case sensitivity 
    found = False

    for book in books: # searches for book title or author and prints if found 
        if search in book['title'].lower():
            found = True
            print('Item found:', book['title'], '-', book['author'])
        elif search in book['author'].lower():
            found = True 
            print('Item found:', book['title'], '-', book['author'])

    if not found:
        print('Item not found')

def search_date(): # Prompts user for a date to search, within a year range, to search for books in dictionary published within those years
    print('Enter a date range to search') # prints title and author
    year_start = int(input('From year: '))
    year_end = int(input('To year: '))
    print('')
    found = False

    for book in books: # loop to search for books within the years; conditional statements and comparison operators to find them
        if book['year'] >= year_start and book['year'] <= year_end:
            found = True
            print(f"{book['title']} - {book['author']}")

    if not found: 
        print('No items found')

    

def check_out_book(): # Prompts user for a title of book to check out
    get_book = input('Enter a title to check out: ').lower()
    found = False

    for book in books: # Loops to find title in a stored book that's available 
        if get_book in book['title'].lower():
            found = True
            if book['available']:
                print(f"{book['title']} checked out successfully!")
                book['available'] = False
            else:
                found = True
                print('Sorry, this item is currently checked out') # Message if book is not currently available
            break

    if not found:
        print('Item not found')


def return_book(): # Prompts user for a title of a book to return
    return_title = input('Enter a title to return: ').lower()
    found = False 

    for book in books: # Searches title; if book is in dictionary and is unavailable, book is returned
        if return_title in book['title'].lower():
            found = True 
            if not book['available']:
                book['available'] = True
                print(f'{book["title"]} returned successfully!')

    if not found: 
        print('Item not found')

def delete_book(): # Deletes a book from dictionary
    for book in books: # Prints list of books stored
        print(book['title'])
    print('')

    delete_book = input('Which book would you like to delete? Enter full title: ').lower() # Asks user for title 

    for book in books: # If the title given is the title stored, the book is removed from dictionary
        if book['title'].lower() == delete_book:
            books.remove(book)
            print('Item successfully deleted!')
            break

def edit_book(): # Allows user to edit book details, including title, author, date, and availability status 
    for book in books: 
        print(book['title'])
    print('')

    user_select_book = input('Which book would you like to edit? Enter full title: ').lower() # Asks user for a book to edit

    selected_book = None # Variable for a selected book; default is None

    for book in books: 
        if book['title'].lower() == user_select_book: # If the title given matches book title in dictionary,
            selected_book = book # selected_book = book in the dictionary
            break

    if selected_book is None:
        print('Book not found')
        return
   
    select_option = input("Which option would you like to edit? Enter 'title', 'author', 'year', or 'availability': ").lower()
    # Asks user for which option to edit, title, author, year, or availability;
    # If user wants to change title, asks for title and updates it accordingly;
    # The same logic is applied to the subsequent options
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
        new_availability = input('What would you like to change the availability status to? (yes/no) ').lower()
        if new_availability == 'yes' or new_availability == 'y':
            selected_book['available'] = True 
            print(f'The new availability is: {selected_book['available']} ')
        elif new_availability == 'no' or new_availability == 'n':
            selected_book['available'] = False
            print(f'The new availability is: {selected_book['available']}')

def main(): # main function uses all previous functions 

    menu_choice = 0
    while menu_choice != 10:

        print('') # Spaces for formatting
        book_menu() # Runs for book menu 
        print('')
        menu_choice = int(input('What would you like to do? ')) # Asks user number corresponding to menu options
        print('')

        if menu_choice == 1: # If option selected is 1, program views all books stored. Same logic for subsequent options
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
        elif menu_choice < 1 or menu_choice > 11: # If option given is not within 1 and 10, error message occurs
            print('Please choose a valid option')
            print('')
        elif menu_choice == 10: # If user exits, prints goodbye and program ends 
            print('Have a nice day! Happy reading!')
            break

        input('Hit enter to continue') # Asks user to hit enter before continuing with program

main()