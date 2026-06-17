import datetime
birthyear=int(input("Enter your birth year: "))
current_year=datetime.datetime.today().year
age=current_year-birthyear
print("Your age is: ",age)