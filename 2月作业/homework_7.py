import sqlite3 

DATABASE_NAME = 'library.db'

def create_table():
    conn = sqlite3.connect(DATABASE_NAME)
    
    cursor = conn.cursor()

    create_table_query = """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        author TEXT NOT NULL,
        publication_year INTEGER,
        genre TEXT,
        number_of_pages INTEGER,
        number_of_copies INTEGER
    )
    """

    cursor.execute(create_table_query)
    conn.commit()
    conn.close()

def insert_books():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    books = [
        ("Богатый папа, бедный папа", "Роберт Кийосаки", 1997, "Финансы", 336, 10),
        ("Атомные привычки", "Джеймс Клир", 2018, "Саморазвитие", 320, 15),
        ("Подсознание может всё", "Джон Кехо", 1997, "Психология", 192, 8),
        ("Думай и богатей", "Наполеон Хилл", 1937, "Мотивация", 400, 7),
        ("7 навыков высокоэффективных людей", "Стивен Кови", 1989, "Саморазвитие", 400, 6),
        ("Бойся, но делай", "Рут Супеда", 2021, "Психология", 256, 12),
        ("Хитрый как лис, ловкий как тигр", "Роберт Грин", 2018, "Психология", 368, 5),
        ("Эссенциализм", "Грег МакКеон", 2014, "Саморазвитие", 272, 4),
        ("Искусство войны", "Сунь-Цзы", 500, "Философия", 128, 9),
        ("Трансерфинг реальности", "Вадим Зеланд", 2004, "Эзотерика", 400, 11),
        ("Будь лучшей версией себя", "Дэн Вальдшмидт", 2016, "Мотивация", 224, 6),
        ("Сила воли", "Келли Макгонигал", 2012, "Психология", 304, 7)
    ]

    insert_query = """
    INSERT INTO books(name, author, publication_year, genre, number_of_pages, number_of_copies)
    VALUES (?, ?, ?, ?, ?, ?)
    """

    for book in books:
        cursor.execute(insert_query, books)
    conn.commit()
    conn.close()

    if __name__ == "__main__":
        create_table()
        insert_books()




