# SQLite practice for my library program's database
# Note that the author plans to implement the following SQL concepts into his library program in Python
# in December 2026 

# importing SQLite and os module into the program 
import sqlite3 
import os 

connection = sqlite3.connect('library.db') # Creation of a new database called 'library'
cursor = connection.cursor() # cursor used to execute SQL commands

# creation of a new table to store book information
# id is primary key and autoincrements with new additions; title text must be unique, no duplicate entries
cursor.execute(''' 
    CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT UNIQUE, 
    author TEXT, 
    year INTEGER, 
    available INTEGER
    )
''')

cursor.execute('SELECT 1 FROM books LIMIT 1')
# The following list stores books as tuples 
books = [
    ('The Lord of the Rings', 'J.R.R. Tolkien', 1954, 1),
    ('Les Miserables', 'Victor Hugo', 1862, 1),
    ('War and Peace', 'Leo Tolstoy', 1862, 1),
    ('Domesday Book', 'unknown', 1086, 1),
    ('The Tale of Genji', 'Murasaki Shikibu', 1010, 1),
    ('The Holy Bible', 'multiple contributors', 100, 1),
    ('The Pilgrim\'s Progress', 'John Bunyan', 1678, 1),
    ('Testament of Youth', 'Vera Brittain', 1933, 1),
]
# Code runs to insert books with these values if there is no book already with same title 
cursor.executemany(
    'INSERT OR IGNORE INTO books (title, author, year, available) VALUES (?, ?, ?, ?)', 
    books
)
# Example code showing insertion of 'Treasure Island' into the table 
cursor.execute(
    '''INSERT OR IGNORE INTO books
       (title, author, year, available)
       VALUES (?, ?, ?, ?)''',
    ('Treasure Island', 'Robert Louis Stevenson', 1882, 1)
)

# code runs to select all rows from the table 
cursor.execute('SELECT * FROM books')
print(cursor.fetchall())
# os module used to give the path for the library database in files 
print(os.getcwd())
print(os.path.abspath("library.db"))
# commit saves the run and close ends the programs 
connection.commit()
connection.close()
