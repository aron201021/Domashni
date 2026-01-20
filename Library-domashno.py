class LibraryAccount:
    def __init__(self, name):
        self.name = name
        self.books = []

    def borrow_book(self, book_name):
        if len(self.books) >= 3:
            print("Не може да вземете повече от 3 книги!")
        else:
            self.books.append(book_name)
            print(f"Взехте книгата: {book_name}")

    def return_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print(f"Върнахте книгата: {book_name}")
        else:
            print("Грешка: тази книга не е заемана!")

    def list_books(self):
        if not self.books:
            print("Няма заети книги.")
        else:
            print("Заети книги:")
            for book in self.books:
                print("-", book)

account = LibraryAccount("Иван")

account.borrow_book("1984")
account.borrow_book("Под игото")
account.borrow_book("Хари Потър")
account.borrow_book("Властелинът")  

account.list_books()

account.return_book("1984")
account.return_book("Несъществуваща книга")