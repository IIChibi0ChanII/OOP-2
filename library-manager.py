class Library:
    def __init__(self, list_of_books, name):
        self.bookList = list_of_books
        self.name = name
        self.lendDict = {} 
    def displayBooks(self):
        print(f"we have the following books in our library {self.name}:")
        for books in self.bookList:
            print(books)
    def lendBook(self, user, book):
        if book not in self.bookList:
            print("we dont have that book")
        elif book in self.lendDict:
            print(f"book is already owned by {self.lendDict[book]}")
        else:
            self.lendDict[book] = user
            print("lend books list has been updated, you may take the book")
    def addBook(self,book):
        self.bookList.append(book)
        print(f"{book} has been added to the book list")
    def returnBook(self, book):
        if book in self.lendDict:
            del self.lendDict[book]
            print("book has been returned")
        else:
            print("that book wasnt borrowed from us")
if __name__ == '__main__':
    books = Library(['python', "rich dad poor dad", "harry potter", "C++ basics"], "Texas library")
    username = input("welcome to our library please enter your name: ")
    while True:
        print(f"\nHello {username}, welcome to the {books.name}. please choose an option:")
        print("1.display books \n 2.lend a book\n3.add a book \n4.return a book \n5.Quit")
        userChoice = input("enter a choice to continue: ")

        if userChoice == "1":
            books.displayBooks()
        elif userChoice == "2":
            book = input("enter the book you wanna lend")
            books.lendBook(username, book)
        elif userChoice == "3":
            book = input("enter the book you wanna add")
        elif userChoice == "4":
            book = input("enter the book you wanna return")
            books.returnBook(book)
        elif userChoice == "5":
            print("thanks for using our library")
            break