import sqlite3

DATABASE_NAME = "library.db"

def get_books_by_author(author):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    select_query = """
    SELECT name, author, publication_year, genre, number_of_pages, number_of_copies
    FROM books
    WHERE author = ?
    ORDER BY name ASC
    """

    cursor.execute(select_query, (author,))
    books = cursor.fetchall()
    conn.close()

    return books

# def show_books_by_author(author):
#     books = get_books_by_author(author)

if __name__ == '__main__':
    books = get_books_by_author("Роберт Кийосаки")
    print(books)