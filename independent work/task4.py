def invert_dict(data: dict[str, int]) -> dict[int, list[str]]:
    # Значения исходного словаря становятся ключами нового.
    inverted = {value: [] for value in data.values()}
    # Если значение повторяется, все исходные ключи попадут в один список.
    for key, value in data.items():
        inverted[value].append(key)
    return inverted


if __name__ == "__main__":
    data = {"Камень": 32, "Земля": 32, "Стейк": 4}
    print("Исходный словарь:", data)
    print("Обратный словарь:", invert_dict(data))
