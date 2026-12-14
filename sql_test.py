cursor.execute("SELECT 1 FROM books LIMIT 1")

if cursor.fetchone() is None:
    books = [
        ("The Lord of the Rings", "J.R.R. Tolkien", 1954, 1),
        ("Les Miserables", "Victor Hugo", 1862, 1),
        ("War and Peace", "Leo Tolstoy", 1862, 1),
        ("Domesday Book", "unknown", 1086, 1),
        ("The Tale of Genji", "Murasaki Shikibu", 1010, 1),
        ("The Holy Bible", "multiple contributors", 100, 1),
        ("The Pilgrim's Progress", "John Bunyan", 1678, 1),
        ("Testament of Youth", "Vera Brittain", 1933, 1),
    ]

    cursor.executemany(
        "INSERT INTO books (title, author, year, available) VALUES (?, ?, ?, ?)",
        books,
    )

cursor.execute("SELECT * FROM books")
print(cursor.fetchall())

cursor.execute('SELECT * FROM books')
existing_books = cursor.fetchall()

if existing_books is None: 
    cursor.execute('''
        INSERT INTO books 
            (title, author, year, available)
            VALUES ('The Lord of the Rings', 'J.R.R. Tolkien', 1954, 1)
        ''')
    cursor.execute('''
        INSERT INTO books 
            (title, author, year, available)
            VALUES ('Les Miserables', 'Victor Hugo', 1862, 1)
        ''')
    cursor.execute('''
        INSERT INTO books
            (title, author, year, available)
            VALUES ('War and Peace', 'Leo Tolstoy', 1862, 1)
        ''')
    cursor.execute('''
        INSERT INTO books 
            (title, author, year, available)
            VALUES ('Domesday Book', 'unknown', 1086, 1)
        ''')
    cursor.execute('''
        INSERT INTO books 
            (title, author, year, available)
            VALUES ('The Tale of Genji', 'Murasaki Shikibu', 1010, 1)
        ''')
    cursor.execute('''
        INSERT INTO books 
            (title, author, year, available)
            VALUES ('The Holy Bible', 'multiple contributors', 100, 1)
        ''')
    cursor.execute('''
        INSERT INTO books 
            (title, author, year, available)
            VALUES ('The Pilgrim\'s Progress', 'John Bunyan', 1678, 1)
        ''')
    cursor.execute('''
        INSERT INTO books 
            (title, author, year, available)
            VALUES ('Testament of Youth', 'Vera Brittain', 1933, 1)
        ''')
else: 
    pass