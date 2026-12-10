text = input("Введите произвольную строку: ")

counts = {}
for char in text.lower():
    counts[char] = counts.get(char, 0) + 1

print(counts)
