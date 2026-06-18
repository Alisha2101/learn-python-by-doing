class Book:
    def __init__(self):
        self.books={}
    def add_book(self):
        isbn=int(input("name of the book:"))
        authorname=input("author name:")
        self.books[isbn]=authorname
    def displaybook(self):
        print(self.books)
    def searchbook(self):
        isbn=int(input("enter book id"))
        if isbn in self.books:
            print(self.books[isbn])
        else:
            print("book not found")
    def delete(self):
        isbn=int(input("enter isbn to delete:"))
        if isbn in self.books:
            del self.books[isbn]
obj=Book()
    
while True:

    print("\n===== BOOK MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        obj.add_book()

    elif choice == 2:
        obj.displaybook()

    elif choice == 3:
        obj.searchbook()

    elif choice == 4:
        obj.delete()

    elif choice == 5:
        print("Program Ended")
        break
    


        