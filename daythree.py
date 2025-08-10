class Item:
    def __init__(self,title):
        self.title= title
        self.available = True

    def title_(self):
        return self.title
    
    def is_available(self):
        return self.available
    
    def availability(self,status):
        self.available= status

    def __str__(self):
        return f"{self.title}"
    
class BorrowBook(Item):
    def borrow(self):
        if self.is_available():
            self.availability(False)
            print(f'you borrowed {self.title_()}')
        else:
            print({self.title_()},'is not available')

    def return_(self):
        if not self.is_available():
            self.availability(True)
            print('You returned',self.title_())
        else:
            print(self.title_(),'Not borrowed')


class Library:
    def __init__(self):
        self.books =[]

    def addbook(self,book):
        self.books.append(book)
        print(f'Book added {book}')

    def removebook(self,title):
        for book in self.books:
            if book.title_()== title:
                self.books.remove(book)
                print(f"book removed {book}")
                return
        print('book not found')
    


lib =Library()
book1 = BorrowBook("abc")
book2 = BorrowBook("xyz")


lib.addbook(book1)
lib.addbook(book2)
lib.removebook('xyz')
book1.borrow()
book2.borrow()
book1.return_()
book2.return_()