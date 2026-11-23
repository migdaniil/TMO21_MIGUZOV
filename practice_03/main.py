# ЗАДАНИЕ 1
g = (x for x in range(1, 4))
print(list(g))

# ЗАДАНИЕ 2
def announce(func):
    def wrapper():
        print("Начинаем")
        return func()
    return wrapper

@announce
def hello():
    print("Привет!")

hello()