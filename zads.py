try:
    V0 = int(input('Начальная скорость: '))
    V = int(input("Конечная скорость: "))
    t = int(input("Время: "))
except (ValueError,TypeError):
    print('Нельзя вводить строки или тип данных не соответствует')
if t == 0:
    raise MyEx('Время не может быть 0')


def decorator(func):
    def wrapper(V0,V,t):
        S = ((V + V0) / 2) * t
        res = func(V,V0,t)
        print('Расстояние: ',S)
        print('Ускорение: ',res)
        return res
    return wrapper

@decorator
def Avt(V0,V,t):
    a = (V - V0) / t
    return a

Avt(V0,V,t)
#gg