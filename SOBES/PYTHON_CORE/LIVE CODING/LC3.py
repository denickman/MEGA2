



def outer(fruit: str):
    def inner():
        print(f'I remember {fruit}')
    return inner

box = outer('Apple')
box()


print('=====================================')


def simple_gen():
    '''
    Доходит до sent = yield "первое значение" — останавливается прямо тут, 
    ещё даже не присвоив sent (присваивание — это последнее, что происходит на этой строке, а yield прерывает выполнение раньше)
    '''
    sent = yield "первое значение"
    print("получил:", sent)
    # sent2 = yield "второе значение"
    # print("получил:", sent2)



g = simple_gen()
print("operation: next")
print(next(g))        # старт\n первое значение
print("operation: 666")
print(g.send(666))    # получил: 666\n второе значение
print("operation: 111")
print(g.send(111))    # получил: 111\n [а дальше падение в StopIteration — печатать уже нечего]


# g.send(666)
# g.send(111)



pass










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



print("=====================================")


def read_file_by_words(filename: str):
    with open(filename, encoding='utf-8') as f:
        text = f.read()

        words_iter = iter(text.split())

        count = 1  # сколько слов отдавать за раз, по умолчанию 1


        while True:
            chunk = []

            for _ in range(count):
                try:
                    chunk.append(next(words_iter))
                except StopIteration:
                    break # слова закончились раньше, чем набрали нужное количество

            if not chunk:
                return  # слов совсем не осталось — завершаем генератор

            '''
            Разложи это на "туда" и "обратно":
            
            Операция 1 — ОТДАЁТ наружу (вправо от yield):
            ' '.join(chunk) — это строка, например "guys how are you doing". 
            Она летит наружу, тому, кто вызвал next()/.send(). Это то, что ты видишь в print(...).
            
            Операция 2 — ПОЛУЧАЕТ значение (в sent, слева от yield):
            Когда кто-то потом вызовет .send(какое-то_значение) — вот это какое-то_значение 
            (не строка из операции 1, а то, что прислали в .send()) попадает в sent.
            
            Это две полностью независимые переменные с разным содержимым, просто написанные в одной строке. 
            Строка, которая ушла через yield, и значение, которое пришло через .send() — не связаны друг с другом никак.
            '''

            sent = yield ' '.join(chunk)
            print("sent:", sent)
            # sent — это то, что прислали через .send(), либо None через next()

            if sent is not None:
                count = sent
            else:
                count = 1

            # count = sent if sent is not None else 1




rfbw = read_file_by_words('file.txt')

print("NEXT--")
print(next(rfbw))
# генератор стартует: count=1, берёт 1 слово, yield'ит его
# пауза на строке "sent = yield ..."

print("SEND--")
print(rfbw.send(1))
# возобновляется: sent = 5, count = 5
# следующая итерация while: берёт 5 слов, yield'ит их строкой через пробел
# пауза

for word in rfbw:
    print(word)
    # for вызывает next() → sent = None → count = 1
    # каждый раз берёт по 1 слову, пока слова не закончатся



























































