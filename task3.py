def fibonacci():
    '''Генератор чисел фибоначчи'''
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
# Объявление
fib = fibonacci()

print("Первые 10 чисел фибоначчи:")
for _ in range(10):
    # Вывод первых 10 значений.
    print(next(fib))