# Лабораторная работа № 9

Практические задания по Python: словари, множества и генераторы.

## Задания лабораторной

Запускать команды из корневой папки проекта:

```bash
python task1.py
python task2.py
python task3.py
python task4.py
```

- `task1.py` — находит самое частое слово во введённом тексте.
- `task2.py` — выводит уникальные IP-адреса из списка.
- `task3.py` — выводит первые 10 чисел Фибоначчи с помощью генератора.
- `task4.py` — консольная телефонная книга: добавление, поиск, удаление и просмотр контактов.

## Самостоятельная работа

```bash
python "independent work/inventory.py"
python "independent work/task2.py"
python "independent work/task3.py"
python "independent work/task4.py"
python "independent work/task5.py"
python "independent work/task6.py"
```

- `independent work/inventory.py` — консольный инвентарь: просмотр, добавление, удаление и изменение количества предметов.
- `independent work/task2.py` — находит общие слова двух текстов.
- `independent work/task3.py` — лениво разбивает последовательность на группы заданного размера.
- `independent work/task4.py` — меняет местами ключи и значения словаря, собирая ключи с одинаковым значением в список.
- `independent work/task5.py` — читает `logs.txt` из той же папки и считает запросы со статусом `200` для каждого IP-адреса.
- `independent work/task6.py` — выводит первые 20 простых чисел с помощью бесконечного генератора.

Чтобы изменить пример генератора, отредактируйте вызов `batch_generator(range(1, 8), 3)` в `independent work/task3.py`.
