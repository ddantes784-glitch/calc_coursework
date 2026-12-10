def load_history():
    """Загружает историю вычислений из файла"""
    history = []
    try:
        with open("history.txt", "r", encoding="utf8") as file:
            history = file.readlines()
    except FileNotFoundError:
        pass
    except OSError:
        print("Ошибка чтения файла истории")
    return history


def show_history(history):
    """Показывает историю вычислений"""
    print("История вычислений")
    if not history:
        print("История вычислений пуста")
    else:
        for record in history:
            print(record)


def calculate(numbers, operation):
    """Выполняет математическую операцию"""
    if operation == "+":
        return sum(numbers)
    elif operation == "-":
        result = numbers[0]
        for i in range(1, len(numbers)):
            result -= numbers[i]
        return result
    elif operation == "*":
        result = 1
        for number in numbers:
            result *= number
        return result
    elif operation == "/":
        result = numbers[0]
        for i in range(1, len(numbers)):
            if numbers[i] == 0:
                return "На ноль делить нельзя"
            result /= numbers[i]
        return result
    elif operation == "**":
        if len(numbers) != 2:
            return "Для возведения в степень нужны два числа"
        try:
            return numbers[0]**numbers[1]
        except ZeroDivisionError:
            return "Значение не определено"
        except OverflowError:
            return "Слишком большое число"
    elif operation == "%":
        if len(numbers) != 2:
            return "Для операции '%' необходимо ввести два числа"
        if numbers[1] == 0:
            return "Нельзя делить на ноль"
        return numbers[0] % numbers[1]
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

        operation = input("Выберите операцию (+, -, *, /, **, %): ")
        if operation not in ("+", "-", "*", "/", "**", "%"):
            print("Вы ввели неизвестную операцию")
            continue
        numbers = []
        while True:
            try:
                count = int(input("Сколько чисел будем использовать? "))
                if operation in ("**", "%") and count != 2:
                    print("Для этой операции необходимо ровно два числа")
                elif count < 2:
                    print("Нужно ввести минимум два числа")
                else:
                    break
            except ValueError:
                print("Введите целое число")
        for i in range(count):
            while True:
                try:
                    number = float(input(f"Введите число №{i + 1}: "))
                    numbers.append(number)
                    break
                except ValueError:
                    print("Нужно ввести число")
        success = False
        result = calculate(numbers, operation)
        if isinstance(result, str):
            print(result)
        else:
            success = True
            print(result)
        if success:
            expression = f" {operation} ".join(map(str, numbers))
            record = f"{expression} = {result}"
            if save_history(record):
                history.append(record)
    elif choice == "2":
        show_history(history)
    elif choice == "3":
        print("Завершение программы")
        break
    else:
        print("Неверный выбор")
