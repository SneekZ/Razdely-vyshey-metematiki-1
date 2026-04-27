import math

# функция
def f(x):
    return 8 * math.cos(x) - x - 6

# параметр
lam = 0.1

# начальное приближение
x = 0.5

eps = 0.0001

n = 0

# итерации
while True:
    x_new = x + lam * f(x)
    print(f"Итерация {n}, результат {x}")
    
    if abs(x_new - x) < eps:
        break
    
    x = x_new
    n += 1

print("Корень:", x_new)