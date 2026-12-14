# SQLite practice for my library program's database

import sqlite3 
import os 

connection = sqlite3.connect('library.db')
cursor = connection.cursor()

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

cursor.executemany(
    'INSERT OR IGNORE INTO books (title, author, year, available) VALUES (?, ?, ?, ?)', 
    books
)

cursor.execute(
    '''INSERT OR IGNORE INTO books
       (title, author, year, available)
       VALUES (?, ?, ?, ?)''',
    ('Treasure Island', 'Robert Louis Stevenson', 1882, 1)
)


cursor.execute('SELECT * FROM books')
print(cursor.fetchall())

print(os.getcwd())
print(os.path.abspath("library.db"))

connection.commit()
connection.close()