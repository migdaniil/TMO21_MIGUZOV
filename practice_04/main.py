# 1 Область видимости
x = 27

def show():
    x = 17
    print(x)

show()
print(x)

# Вывод:
# 16
# 26
# 2 Args
def total(*args):
    return sum(args)

print(total(16, 17, 18))

# 3 Kwargs
def person(**kwargs):
    name = kwargs.get("name", "Гость")
    age = kwargs.get("age", 0)
    return name, age

print(person(name="Юля", age=17))

# 4 Функция как параметр
def increase(x):
    return x + 1

def apply(func, value):
    return func(value)

print(apply(increase, 5))

# 5 Рекурсия
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)

countdown(5)