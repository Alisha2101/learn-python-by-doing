marks = {'Aman': 75, 'Munish': 82, 'Karan': 65, 'Harsh': 90, 'Rahul': 55}


print("All Students and Marks:")
for name, score in marks.items():
    print(name, ":", score)

high_scorers = [name for name, score in marks.items() if score > 70]
print("score more then 70", high_scorers)

topper = max(marks, key=marks.get)
print("highest score ",topper)

