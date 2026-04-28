"""
Главный файл программы
"""

from modules import books, create_book, read_book, read_books, update_book, delete_book


def main():
    """
    Выводит меню
    Обрабатывает операции введенные пользователем.
    При неверном вводе снова выводит меню.
    """
    while True:
        print("""
========================
       LIBRARY
========================
1 - Добавить книгу
2 - Показать все книги
3 - Показать книгу по ID
4 - Обновить книгу
5 - Удалить книгу
6 - Выход
""")
        try:
            operation = int(input("-->"))
        except ValueError:
            print("Ошибка: нужно ввести число от 1 до 6")
            continue

        if operation == 1:
            new_book = create_book(max(books.keys()) if books else 0)
            books.update(new_book)

        elif operation == 2:
            read_books()

        elif operation == 3:
            try:
                book_id = int(input("Введи ID для книги: "))
                read_book(book_id)
            except ValueError:
                print("Ошибка: ID должен быть числом ")

        elif operation == 4:
            try:
                book_id = int(input("Введи ID для книги: "))
                update_book(book_id)

                print("\nОбновленная книга: ")
                read_book(book_id)
                
            except ValueError:
                print("Ошибка: ID должен быть числом ")

        elif operation == 5:
            try:
                book_id = int(input("Введи ID для книги: "))
                delete_book(book_id)
            except ValueError:
                print("Ошибка: ID должен быть числом")

        elif operation == 6:
            print("Пока-пока")       
            break 

        else:
            print("Нет такого пункта меню")


main()

