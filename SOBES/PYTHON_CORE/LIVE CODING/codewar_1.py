def sum_dig_pow(a, b):
    result = []  # сюда будем складывать подходящие числа

    for n in range(a, b + 1):  # перебираем каждое число n от a до b включительно

        # шаг 1: превращаем число n в строку, чтобы пройтись по цифрам
        n_as_string = str(n)

        # шаг 2: разбиваем строку на отдельные цифры (каждый символ -> число)
        digits = []
        for char in n_as_string:
            digit = int(char)
            digits.append(digit)

        # шаг 3: считаем сумму, где каждая цифра возводится в степень = её номер по порядку (с 1)
        total = 0
        position = 1
        for digit in digits:
            total = total + digit ** position
            position = position + 1

        # шаг 4: если сумма равна самому числу n - оно подходит
        if total == n:
            result.append(n)

    return result