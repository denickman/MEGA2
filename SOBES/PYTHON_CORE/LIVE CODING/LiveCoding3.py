
x = 10

print(id(x))

x = x + 1

print(id(x))


print(dir(object))
print(int.__mro__)




import cProfile
print("=====================================")
import cProfile

def slow_function():
    total = 0
    for i in range(10**6):
        total += i ** 2
    return total

cProfile.run('slow_function()')



print("=====================================")

gen = (x for x in [1,2,3])

# print(list(gen))
#
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))


print("=====================================")


def my_gen():
    yield 1
    yield 2
    return  3
    yield 4

for i in my_gen():
    print(i)



print("=====================================")



import functools
import time


def retry(attempts, delay=0, exception=(Exception,)):
    """
       attempts   — сколько всего попыток сделать (включая первую)
       delay      — пауза между попытками в секундах (опционально)
       exceptions — какие исключения считать "временным сбоем" и ретраить
       """

    def decorate(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exception as e:
                    if attempt == attempts:
                        raise # последняя попытка — пробрасываем ошибку дальше
                if delay:
                    time.sleep(delay)
        return wrapper
    return decorate


@retry(attempts=3, delay=1)
def flaky_request():
    import random
    if random.random() < 0.7:
        raise ConnectionError('Service is temporary unavailable')
    return 'Success'


print("=====================================")


def echo():
    while True:
        received = yield          # пауза, ждём, что нам пришлют
        print(f"Получено: {received}")

gen = echo()
next(gen)          # обязательный "разгон" — доводим генератор до первого yield
gen.send("привет")  # Получено: привет
gen.send("пока")    # Получено: пока




































































