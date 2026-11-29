import functools


# Creational (порождающие) — как создавать объекты
# Singleton — только один экземпляр класса на всё приложение

class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

config1 = Singleton()
config2 = Singleton()
print(config1 is config2)  # True — один и тот же объект



# Важный нюанс для собеса: в Python Singleton часто считается анти-паттерном/избыточным,
# потому что модуль сам по себе уже синглтон — модуль импортируется один раз, и дальше весь
# код получает ту же инстанс переменной:

# config.py
settings = {"debug": True}

# в любом другом файле:
# from config import settings  # всегда один и тот же объект, без всякого класса
# На практике в Python Singleton-класс реально используют реже, чем в Swift/Java — чаще просто модуль-уровневая переменная
# или functools.lru_cache на фабричной функции.



# =====================
# Factory Method — скрыть логику создания объекта за функцией


class EmailNotifier:
    def send(self, message): print(f"Email: {message}")

class SMSNotifier:
    def send(self, message): print(f"SMS: {message}")

def notifier_factory(channel: str):
    notifiers = {"email": EmailNotifier, "sms": SMSNotifier}
    return notifiers[channel]()

notifier = notifier_factory("email")
notifier.send("Привет!")  # Email: Привет!



# Клиентский код не знает, какой конкретно класс создаётся — только строку-идентификатор.
# Удобно, когда логика выбора класса может усложниться (проверки, конфиги) — вся сложность инкапсулирована в одном месте.












# =====================
# Builder — пошаговое построение сложного объекта

class Pizza:
    def __init__(self):
        self.toppings = []

class PizzaBuilder:
    def __init__(self):
        self._pizza = Pizza()

    def add_cheese(self):
        self._pizza.toppings.append("cheese")
        return self  # возвращаем self — для method chaining

    def add_pepperoni(self):
        self._pizza.toppings.append("pepperoni")
        return self

    def build(self):
        return self._pizza

pizza = PizzaBuilder().add_cheese().add_pepperoni().build()

# Полезно, когда у объекта много опциональных параметров и конструктор с кучей аргументов становится нечитаемым.









# Structural (структурные) — как компоновать объекты


# =====================
# Adapter — подогнать несовместимый интерфейс под нужный


class OldPaymentSystem:
    def make_payment(self, amount_in_cents):
        print(f"Платёж на {amount_in_cents} центов")

class PaymentAdapter:
    def __init__(self, old_system: OldPaymentSystem):
        self._old_system = old_system

    def pay(self, amount_in_dollars):  # новый интерфейс, которого ждёт остальной код
        self._old_system.make_payment(int(amount_in_dollars * 100))

adapter = PaymentAdapter(OldPaymentSystem())
adapter.pay(10.50)  # Платёж на 1050 центов

# Классика для работы со старым legacy-кодом или сторонними библиотеками, интерфейс которых не совпадает с тем, что ждёт твой код.



# =====================
# Decorator — добавить поведение функции/классу без изменения её кода

# Тут важно сказать на собесе: в Python этот паттерн встроен в сам язык через синтаксис @decorator —
# это не просто "похоже на паттерн", это он и есть, нативно поддержанный синтаксисом. Наш же retry из начала разговора — чистый пример:

def retry(attempts):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            ...
        return wrapper
    return decorator

# Декоратор "оборачивает" функцию дополнительным поведением (повторные попытки), не трогая код самой обёрнутой функции — классический Decorator Pattern в чистом виде.







# Behavioral (поведенческие) — как объекты взаимодействуют
# =====================


# Strategy — взаимозаменяемые алгоритмы за одним интерфейсом

class SortStrategy:
    def sort(self, data): raise NotImplementedError

class QuickSort(SortStrategy):
    def sort(self, data): return sorted(data)  # упрощённо

class ReverseSort(SortStrategy):
    def sort(self, data): return sorted(data, reverse=True)

class Sorter:
    def __init__(self, strategy: SortStrategy):
        self._strategy = strategy

    def sort(self, data):
        return self._strategy.sort(data)

sorter = Sorter(ReverseSort())
print(sorter.sort([3, 1, 2]))  # [3, 2, 1]



# В Python часто даже проще — вместо классов-стратегий просто передают функцию как параметр
# (функции первого класса, помнишь прошлый вопрос про higher-order functions), не обязательно городить иерархию классов:

def sort_with_strategy(data, strategy_func):
    return strategy_func(data)

sort_with_strategy([3, 1, 2], lambda d: sorted(d, reverse=True))


# =====================

# Observer — подписчики реагируют на события
class EventPublisher:
    def __init__(self):
        self._subscribers = []

    def subscribe(self, callback):
        self._subscribers.append(callback)

    def notify(self, event):
        for callback in self._subscribers:
            callback(event)

publisher = EventPublisher()
publisher.subscribe(lambda e: print(f"Logger: {e}"))
publisher.subscribe(lambda e: print(f"Email alert: {e}"))
publisher.notify("Order created")
# Logger: Order created
# Email alert: Order created


















