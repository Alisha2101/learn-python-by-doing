from datetime import datetime

today = datetime.today()

birthday = datetime(2026, 7,16)

days_left = (birthday - today).days

print("Days left =", days_left)