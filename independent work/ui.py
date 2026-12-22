

def show_menu(title: str, items: list):
    """Выводит меню с заголовком и пунктами."""
    print("\n=== " + title.strip() + " ===")
    for index, item in enumerate(items, start = 1):
        print(f"{index}. {item.strip()}")
    print(f"0. Выход")

def ask_choice(count: int | None) -> int:
    """Спрашивает у пользователя его выбор из списка.

    Принимает: 
        сount - количество вариантов ответа    
    """
    try:
        choice = int(input("Ваш выбор: "))
        if 0 <= choice <= count:
            return choice
        else:
            print("Такого варианта нет.\n")
            return
    except ValueError:
        print("Введите целое число!\n")
        return

def pause():
    """Задержка после выполнения функции"""
    input("Нажмите Enter чтобы продолжить...\n")