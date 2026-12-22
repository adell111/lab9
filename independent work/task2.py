text1 = "Python помогает писать простые программы"
text2 = "Простые программы можно писать на Python"

common_words = sorted(set(text1.lower().split()) & set(text2.lower().split()))

print("Общие слова:", ", ".join(common_words))
