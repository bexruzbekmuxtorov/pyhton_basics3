languages = {}
n = int(input("Nechta til bilasiz: "))
for i in range(n):
    lang = input("Til kiriting: ")
    languages[lang] = "biladi"
if "Python" in languages:
    print("Siz Python bo'yicha dasturchisiz")
elif "JavaScript" in languages:
    print("Siz veb dasturchisiz")
else:
    print("Siz dasturchi emassiz")