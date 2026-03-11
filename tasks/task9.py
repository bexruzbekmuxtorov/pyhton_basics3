words = []
for i in range(10):
    word = input("So'z kiriting")
    words.append(word)
duplicates = set()
for word in words:
    if words.count(word) > 1:
        duplicates.add(word)
print("Takrorlangan so'zlar:", list(duplicates))