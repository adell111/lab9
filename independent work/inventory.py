from ui import * 

MAIN_MENU= [
    "Посмотреть инвентарь",
    "Добавить предмет в инвентарь",
    "Убрать предмет из инвенторя",
    "Обновить количество предмета",
]

INVENTORY = {
    "Камень": 32,
    "Железная кирка": 1,
    "Земля": 128,
    "Стейк": 46,
}

def show_inv():
    """Вывод инвенторя"""
    print("В инвенторе лежит:")
    for number, (item, count) in enumerate(INVENTORY.items(), start=1):
        print(f"{number}. {item} - {count}шт.")

def choose_item():
    """Выбор предмета из инвенторя"""
    if not INVENTORY:
        print("Инвентарь пуст.")
        return
    show_inv()
    try:
        number = int(input("Введите номер предмета: "))
        if not 1 <= number <= len(INVENTORY):
            raise ValueError
    except ValueError:
        print("Неверный номер.")
        return
    return list(INVENTORY)[number - 1]

def add_inv():
    """Добавление предмета в инвентарь"""
    if len(INVENTORY) >= 8:
        print("Инвентарь переполнен.  Выбросите один из предметов.")
        return
    item = input("Введите какой предмет хотите добавить: ").strip()
    if not item:
        print("Название предмета не может быть пустым.")
        return
    try:
        count = int(input("Введите сколько штук: "))
        if count <= 0:
            raise ValueError
    except ValueError:
        print("Введите натуральное число")
        return
    if item in INVENTORY:
        INVENTORY[item] += count
    else:
        INVENTORY[item] = count
    print("Предмет добавлен.")

def remove_inv():
    """Удаление предмета"""
    item = choose_item()
    if item is None:
        return
    del INVENTORY[item]
    print("Предмет убран.")

def update_inv():
    """Обновление предмета"""
    item = choose_item()
    if item is None:
        return
    try:
        count = int(input("Введите новое количество: "))
        if count < 0:
            raise ValueError
    except ValueError:
        print("Введите натуральное число")
        return
    INVENTORY[item] = count
    print("Количество обновлено.")

print("Добро пожаловать в свой инвентарь!")
while True:
    show_menu("Главное меню", MAIN_MENU)
    choice = ask_choice(len(MAIN_MENU))
    if choice == 0:
        print("Работа завершена.")
        break
    elif choice is None:
        continue
    elif choice == 1:
        show_inv()
        pause()
    elif choice == 2:
        add_inv()
    elif choice == 3:
        remove_inv()
    elif choice == 4:
        update_inv()


