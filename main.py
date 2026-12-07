def load_history():
    """Загружает историю вычислений из файла"""
    history = []
    try:
        with open("history.txt", "r", encoding="utf8") as file:
            history = file.readlines()
    except FileNotFoundError:
        pass
    return history


def show_history(history):
    """Показывает историю вычислений"""
    print("История вычислений")
    if not history:
        print("История вычислений пуста")
    else:
        for record in history:
            print(record)


