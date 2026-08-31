import numpy as np

def f(vars):
    """Определение системы уравнений F(x, y) = 0"""
    x, y = vars
    f1 = np.cos(y + 0.5) + x - 0.8
    f2 = np.sin(x) - 2*y - 1.6
    return np.array([f1, f2])

def jacobian(vars):
    """Матрица Якоби для системы"""
    x, y = vars
    # df1/dx, df1/dy
    # df2/dx, df2/dy
    return np.array([
        [1, -np.sin(y + 0.5)],
        [np.cos(x), -2]
    ])

def newton_method(start_point, tol=1e-4, max_iter=100):
    x_n = np.array(start_point, dtype=float)
    
    print(f"{'Итер.':<10} | {'x':<12} | {'y':<12} | {'Невязка':<12}")
    print("-" * 55)

    for i in range(max_iter):
        f_val = f(x_n)
        j_val = jacobian(x_n)
        
        # Проверка нормы невязки (насколько мы близки к нулю)
        residual = np.linalg.norm(f_val)
        print(f"{i:<10} | {x_n[0]:<12.6f} | {x_n[1]:<12.6f} | {residual:<12.6f}")

        if residual < tol:
            return x_n
        
        # Решаем линейную систему J * delta = -F
        delta = np.linalg.solve(j_val, -f_val)
        x_n = x_n + delta

    return x_n

# Начальное приближение на основе графиков из изображение_2.png
initial_guess = [0.0, -0.8]
solution = newton_method(initial_guess)

print("-" * 55)
print(f"Решение найдено: x = {solution[0]:.5f}, y = {solution[1]:.5f}")