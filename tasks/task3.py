email = input("Elektron pochta kiriting: ")
if "@" not in email:
    print("Noto'g'ri elektron pochta manzili")
elif email.endswith("@gmail.com"):
    print("Bu Gmail provayderi")
elif email.endswith("@yahoo.com"):
    print("Bu Yahoo provayderi")
elif email.endswith("@outlook.com"):
    print("Bu Outlook provayderi")
else:
    print("Noto'g'ri elektron pochta manzili")