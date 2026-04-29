class ArrayList:
    def __init__(self):
        self.MEMORY_SPACE = 10
        self.lastPosition = 0
        self.array = [None] * self.MEMORY_SPACE
        
    def get(self, position:int):
        if (position < 0 or position > (self.size() - 1)):
            raise IndexError("Index out of bounds exception")
        return self.array[position]
    
    def updateRemoveArray(self, start: int, end: int):
        for index in range(start, end):
            self.array[index] = self.array[index + 1]
        self.lastPosition -= 1
        
    def updateInsertArray(self, start: int, end: int):
        for index in range(start, end, -1):
            self.array[index] = self.array[index-1]
        self.lastPosition += 1
        
    def removeAll(self):
        self.lastPosition = 0
        
    def add(self, value):
        if (self.lastPosition == self.capacity()):
            self.resizeMemory()
        self.array[self.lastPosition] = value
        self.lastPosition += 1
        
    def insertAt(self, value, position:int):
        if (position < 0 or position > self.lastPosition):
            raise IndexError("Index out of bounds exception")
        if (self.lastPosition == self.capacity()):
            self.resizeMemory()
        self.updateInsertArray(self.lastPosition, position)
        self.array[position] = value
        
    def removeAt(self, position:int):
        if (position < 0 or position > (self.size()-1)):
            raise IndexError("Index out of bounds exception")
        copy = self.array[position]
        self.updateRemoveArray(position, self.size() - 1)
        return copy
    
    def remove(self):
        last = self.array[self.lastPosition - 1]
        self.lastPosition -= 1
        return last
    
    def capacity(self):
        return len(self.array)
    
    def size(self):
        return self.lastPosition 
    
    def print(self):
        for position in range (0, self.lastPosition):
            print(self.array[position])

    def resizeMemory(self):
        print("Mais memoria man")
        newArray = [None] * (self.capacity() * 2)
        for position in range(self.capacity()):
            newArray[position] = self.array[position]
        self.array = newArray


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.borrowed = False

    def borrow_book(self):
        if self.borrowed:
            print("This book is already borrowed.")
        else:
            self.borrowed = True
            print("Book borrowed successfully.")

    def return_book(self):
        if not self.borrowed:
            print("This book was not borrowed.")
        else:
            self.borrowed = False
            print("Book returned successfully.")

    def __str__(self):
        status = "Borrowed" if self.borrowed else "Available"
        return f"Title: {self.title} | Author: {self.author} | Year: {self.year} | Status: {status}"


class Library:
    def __init__(self):
        self.books = ArrayList()

    def add_book(self, title, author, year):
        book = Book(title, author, year)
        self.books.add(book)
        print("Book added successfully.")

    def list_books(self):
        if self.books.size() == 0:
            print("No books registered.")
            return

        print("\nLibrary books:")
        for position in range(self.books.size()):
            book = self.books.get(position)
            print(f"{position + 1}. {book}")

    def borrow_book(self, book_number):
        position = book_number - 1
        book = self.books.get(position)
        book.borrow_book()

    def return_book(self, book_number):
        position = book_number - 1
        book = self.books.get(position)
        book.return_book()

    def remove_book(self, book_number):
        position = book_number - 1
        removed_book = self.books.removeAt(position)
        print(f"Book removed: {removed_book.title}")


def show_menu():
    print("\n===== Library System =====")
    print("1. Add book")
    print("2. List books")
    print("3. Borrow book")
    print("4. Return book")
    print("5. Remove book")
    print("6. Exit")


def main():
    library = Library()

    while True:
        show_menu()
        option = input("Choose an option: ")

        if option == "1":
            title = input("Book title: ")
            author = input("Book author: ")
            year = input("Publication year: ")
            library.add_book(title, author, year)

        elif option == "2":
            library.list_books()

        elif option == "3":
            library.list_books()

            try:
                book_number = int(input("Enter the book number: "))
                library.borrow_book(book_number)
            except ValueError:
                print("Invalid input. Please enter a number.")
            except IndexError:
                print("Invalid book number.")

        elif option == "4":
            library.list_books()

            try:
                book_number = int(input("Enter the book number: "))
                library.return_book(book_number)
            except ValueError:
                print("Invalid input. Please enter a number.")
            except IndexError:
                print("Invalid book number.")

        elif option == "5":
            library.list_books()

            try:
                book_number = int(input("Enter the book number: "))
                library.remove_book(book_number)
            except ValueError:
                print("Invalid input. Please enter a number.")
            except IndexError:
                print("Invalid book number.")

        elif option == "6":
            print("Exiting system...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()