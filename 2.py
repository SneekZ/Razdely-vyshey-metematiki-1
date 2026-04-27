# функция
def f(x):
    return -(x**2 + 9)**(1/3)

# начальное приближение
x = -2.5 

eps = 0.01

n = 0

# итерации
while True:
    x_new = f(x)
    print(f"Итерация {n}, результат {x}")
    
    if abs(x_new - x) < eps:
        break
    
    x = x_new
    n += 1

print("Корень:", x_new)