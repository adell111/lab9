import re

text = input("Введите текст: ")

words = re.findall(r'\b[а-яёa-z]+\b', text.lower())

counts = {}
for word in words:
    counts[word] = counts.get(word,0) + 1

print(f"Самое частое слово: {max(counts, key=counts.get)}")
