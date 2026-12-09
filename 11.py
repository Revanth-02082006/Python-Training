roll=[101, 105, 102, 108, 103]
search=int(input("Enter roll number:"))
if search in roll:
    print("Roll number found:",roll.index(search)+1)
else:
    print("not found")

