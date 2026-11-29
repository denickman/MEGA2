'''
Функция высшего порядка (higher-order function) — это функция, которая принимает другую функцию как аргумент и/или возвращает
функцию как результат. В Python это естественно, потому что функции — "объекты первого класса" (first-class citizens):
их можно передавать, хранить в переменных, класть в списки, возвращать из других функций — как обычные данные.

map(func, iterable) берёт каждый элемент из iterable, прогоняет через func, и отдаёт результат.
Важно: в Python 3 map возвращает ленивый итератор (а не список, как было в Python 2) —
реальные вычисления происходят только когда ты перебираешь результат (list(...), for, next()),
а не в момент вызова map(). Та же философия, что и у генераторов — не считать всё сразу, а по требованию.

Эквивалент через обычный цикл: [x ** 2 for x in numbers] — на практике list comprehension часто читается понятнее,
чем map + lambda, так что map сейчас используют реже, чем раньше.

'''

# map() — применить функцию к каждому элементу
numbers = [1, 2, 3, 4]
squared = map(lambda x: x ** 2, numbers)
print(list(squared))  # [1, 4, 9, 16]





# filter() — оставить только то, что подходит под условие
numbers = [1, 2, 3, 4, 5, 6]
evens = filter(lambda x: x % 2 == 0, numbers)
print(list(evens))  # [2, 4, 6]

# filter(func, iterable) оставляет только те элементы, для которых func(элемент) вернула True.
# Тоже ленивый итератор. Эквивалент: [x for x in numbers if x % 2 == 0].



# reduce() — "свернуть" всю последовательность в одно значение
# Единственная из трёх, которую убрали из встроенных функций в Python 3 — теперь надо явно импортировать из functools:

from functools import reduce

numbers = [1, 2, 3, 4]
total = reduce(lambda acc, x: acc + x, numbers)
print(total)  # 10


# reduce(f, [1, 2, 3, 4])
# = f(f(f(1, 2), 3), 4)
# = f(f(3, 3), 4)
# = f(6, 4)
# = 10



# sorted() / .sort() с key
words = ["banana", "kiwi", "apple"]
sorted(words, key=len)   # ['kiwi', 'apple', 'banana'] — сортировка по длине слова

# key принимает функцию, которая говорит, по какому критерию сравнивать элементы — классический пример функции высшего порядка.



# functools.partial — "заморозка" части аргументов функции

from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(5))  # 25 — exponent уже "зафиксирован"

# Создаёт новую функцию с частью аргументов уже подставленных заранее — полезно, когда одну и ту же функцию с разными
# "настройками по умолчанию" используешь много раз.





# Декораторы — тоже функции высшего порядка (мы их уже писали!)
def retry(attempts):
    def decorator(func):       # принимает функцию
        def wrapper(*args, **kwargs):
            ...
        return wrapper          # возвращает функцию
    return decorator



# Функция, возвращающая функцию (замыкания/closures)
def multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply   # возвращаем функцию

double = multiplier(2)
triple = multiplier(3)
print(double(5))  # 10
print(triple(5))  # 15






