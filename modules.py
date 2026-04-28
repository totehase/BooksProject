books = {
1: {"Name": "Маленький принц",
    "Author": "Антуан Экзюпери",
    "Year": 1946,
     "Read": False
    },
2: {"Name": "Преступление и наказание",
    "Author": "Федор Достоевский",
    "Year": 1866,
     "Read": True
},    
    
}

def create_book(max_id):
    """
    Создает новую книгу запрашивая данные.
    Увеличивает айди на 1.
    Формирует и возвращает книгу в виде словаря.
    """
    new_id = max_id + 1

    Name = input("Название: ")
    Author = input("Автор: ") 
    while True:
        try:
            Year = int(input("Год: "))
            break
        except ValueError:
            print("Ошибка: введите только число")

    Read = input("Прочитано (1 - True, пустой ввод - False): ") == "1"   # Не bool - выдает всегда True, без int - при вводе не цифр крашнется

    return {
        new_id: {
                "Name": Name,
                "Author": Author,
                "Year": Year,
                "Read": Read,
            }
        }


def read_books():
    """
    Выводит все книги из словаря: books.
    """
    for book_id, book in books.items():
        print("Book id: ", book_id)
        for key, value in book.items():
            print(f" {key} : {value}")
        print("\n__________________________________")


def read_book(book_id):
    """
    Выводит одну книгу по ID.
    """
    book = books.get(book_id)

    if not book:
        print("Книга не найдена")
        return

    print("ID:", book_id)
    print("Название: ", book["Name"])
    print("Автор: ", book["Author"])
    print("Год: ", book["Year"])
    print("Прочитано: ", book["Read"])


def update_book(book_id):
    """
    Обновляет данные книги.
    """
    book = books.get(book_id)

    if book is None:
        print("Книга не найдена")
        return
    
    print("Пустой ввод, если не хочешь менять")

    new_Name = input("Название: ")
    new_Author = input("Автор: ")
    new_Year = input("Год: ")
    new_Read = input("Прочитано (1 - True, пустой ввод - False): ")

    if new_Name:
        book["Name"] = new_Name

    if new_Author:
        book["Author"] = new_Author

    if new_Year:
        try:
            book["Year"] = int(new_Year)
        except ValueError:
            print("Год не изменен (введено не число)")

    if new_Read:
        book["Read"] = (new_Read == "1")

    print("Книга обновлена")


def delete_book(book_id):
    """
    Находит книгу по айди и удаляет ее.
    """
    if book_id in books:
        books.pop(book_id)
        print("Книга удалена")
    else:
        print("Книга не найдена")