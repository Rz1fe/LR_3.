import string

words = {}

print("Вводите текст построчно. Пустая строка - конец ввода.")
while True:
    line = input()
    if line == "":
        break
    for word in line.split():
        word = word.lower().strip(string.punctuation)  # нижний регистр + убираем знаки препинания
        if word:
            words[word] = words.get(word, 0) + 1

print("Статистика слов:", words)
