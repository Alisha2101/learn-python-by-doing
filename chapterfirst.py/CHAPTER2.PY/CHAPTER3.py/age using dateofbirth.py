from datetime import datetime

birth_date = input("Enter DOB (DD-MM-YYYY): ")

birth_date = datetime.strptime(birth_date,"%d-%m-%Y")

today = datetime.today()

age = today.year - birth_date.year

print("Age =", age)