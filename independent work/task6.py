def prime_numbers():
    # 2 — первое простое число. Проверяем числа по порядку без верхней границы.
    number = 2
    while True:
        for divisor in range(2, number):
            if number % divisor == 0:
                break
        # Ветка else у цикла выполняется, только если не было break.
        else:
            yield number
        number += 1


if __name__ == "__main__":
    primes = prime_numbers()
    print("Первые 20 простых чисел:")
    # Каждый вызов next() запрашивает у генератора одно простое число.
    for _ in range(20):
        print(next(primes), end=" ")
    print()
