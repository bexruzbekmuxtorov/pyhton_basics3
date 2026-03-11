students = {}
for i in range(5):
    name = input("Talaba ismini kiriting ")
    grade = int(input("Bahosini kiriting "))
    students[name] = grade
for name, grade in students.items():
    if 0 < grade >= 100:
        if grade > 90:
            print(name, "-", "A'lo baho")
        elif grade > 80:
            print(name, "-", "Yaxshi baho")
        elif grade > 70:
            print(name, "-", "Qoniqarli")
        else:
            print(name, "-", "Yomon baho")