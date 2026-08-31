import numpy as np

def f(x, y):
    return -y * np.sin(x**2)

def rk4_step(x, y, h):
    k1 = f(x, y)
    k2 = f(x + 0.5 * h, y + 0.5 * h * k1)
    k3 = f(x + 0.5 * h, y + 0.5 * h * k2)
    k4 = f(x + h, y + h * k3)
    return y + (h / 6.0) * (k1 + 2*k2 + 2*k3 + k4)

def solve_adaptive_rk4(x0=0.0, y0=1.0, x_end=2.0, h0=0.1, eps=1e-4):
    xs, ys = [x0], [y0]
    x, y, h = x0, y0, h0
    
    while x < x_end:
        if x + h > x_end:
            h = x_end - x
            
        # Один шаг длины h
        y_h = rk4_step(x, y, h)
        
        # Два шага длины h/2
        y_half = rk4_step(x, y, h / 2.0)
        y_h2 = rk4_step(x + h / 2.0, y_half, h / 2.0)
        
        # Оценка погрешности по Рунге
        R = abs(y_h2 - y_h) / 15.0
        
        if R > eps:
            # Превышение погрешности — уменьшаем шаг
            h /= 2.0
        else:
            # Шаг успешен
            x += h
            y = y_h2
            xs.append(x)
            ys.append(y)
            
            # Адаптация следующего шага
            if R < eps / 32.0:
                h *= 2.0

    return np.array(xs), np.array(ys)

# Вычисление решения
x_vals, y_vals = solve_adaptive_rk4(x_end=2.0, eps=1e-4)

for x_i, y_i in zip(x_vals[:5], y_vals[:5]):
    print(f"x = {x_i:.4f}, y = {y_i:.6f}")