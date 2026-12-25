# Подключение регулярных выражений
import re

text = input("Введите текст: ")
# Оставляем только слова
words = re.findall(r'\b[а-яёa-z]+\b', text.lower())
# Словарь подсчета слов
counts = {}
for word in words:
    counts[word] = counts.get(word,0) + 1 # Если есть значение ключа, прибавлям один, если нет, создаём ключ и прибавляем единицу
# Вывод максимума из списка по значению словаря
print(f"Самое частое слово: {max(counts, key=counts.get)}")
