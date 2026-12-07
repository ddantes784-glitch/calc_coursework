def load_history():
    """Загружает историю вычислений из файла"""
    history = []
    try:
        with open("history.txt", "r", encoding="utf8") as file:
            history = file.readlines()
    except FileNotFoundError:
        pass
    except OSError:
        print('Ошибка чтения файла истории')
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


history = load_history()

while True:
    print("=== КАЛЬКУЛЯТОР ===")
    print("1) Выполнить вычисление")
    print("2) История вычислений")
    print("3) Выход")
    choice = input("Выбери действие: ")
    if choice == "1":
        print("Вычисление")
        while True:
            try:
                num1 = float(input("Первое число: "))
                break
            except ValueError:
                print("Нужно ввести число")
        while True:
            try:
                num2 = float(input("Второе число: "))
                break
            except ValueError:
                print("Нужно ввести число")
        operation = input("Выберите операцию (+, -, *, /, **, %): ")
        success = False
        result = calculate(num1, operation, num2)
        if isinstance(result, str):
            print(result)
        else:
            success = True
            print(result)
        if success:
            record = f"{num1} {operation} {num2} = {result}"
            if save_history(record):
                history.append(record)
    elif choice == "2":
        show_history(history)
    elif choice == "3":
        print("Завершение программы")
        break
    else:
        print("Неверный выбор")
