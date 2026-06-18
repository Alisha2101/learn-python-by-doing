class Student:
    def __init__(self):
        self.student = {}
    def addstudent(self):
        id = int(input("student id: "))
        name = input("student name: ")
        self.student[id] = name
        print("student added successfully!!")
    def display(self):
        print(self.student)
    def searchstudent(self):
        id = int(input("enter student id: "))
        if id in self.student:
            print("student found:", self.student[id])
        else:
            print("no record found!!")
    def deletestudent(self):
        id = int(input("student id to delete: "))
        if id in self.student:
            del self.student[id]
            print("record deleted!!")
        else:
            print("no record to be found!!")

obj = Student()
while True:
    print("\n----student management system----\n")
    print("1-add student")
    print("2-display student")
    print("3-search student")
    print("4-delete student")
    print("5-exit")
    choice = int(input("enter the choice: "))
    if choice == 1:
        obj.addstudent()
    elif choice == 2:
        obj.display()
    elif choice == 3:
        obj.searchstudent()
    elif choice == 4:
        obj.deletestudent()
    elif choice == 5:
        print("Exiting.")
        break
    else:
        print("Invalid choice, try again.")


        
