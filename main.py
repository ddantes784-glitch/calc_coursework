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


def calculate(a, operation, b):
    """Выполняет математическую операцию"""
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b != 0:
            return a / b
        else:
            return "На ноль делить нельзя"
    elif operation == "**":
        try:
            return a**b
        except ZeroDivisionError:
            return "Значение не определено"
        except OverflowError:
            return "Слишком большое число"
    elif operation == "%":
        if b != 0:
            return a % b
        else:
            return "Нельзя делить на ноль"
    else:
        return "Вы ввели неизвестную операцию"


def save_history(record):
    """Сохраняет историю запросов"""
    try:
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(record + "\n")
            return True
    except OSError:
        print("Ошибка работы с файлом")
        return False