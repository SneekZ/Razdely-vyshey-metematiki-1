import math

# Правые части системы уравнений
def f1(x, y1, y2):
    return y2

def f2(x, y1, y2):
    return 1 + math.exp(x) - y1

# Точное решение для сравнения погрешности
def exact_y(x):
    return math.cos(x) + math.sin(x) + 1 + 0.5 * math.exp(x)

def runge_kutta_4(h, x_end=1.0):
    x = 0.0
    y1 = 2.5
    y2 = 1.5
    
    steps = int(round(x_end / h))
    
    for _ in range(steps):
        k1 = h * f1(x, y1, y2)
        m1 = h * f2(x, y1, y2)
        
        k2 = h * f1(x + h/2, y1 + k1/2, y2 + m1/2)
        m2 = h * f2(x + h/2, y1 + k1/2, y2 + m1/2)
        
        k3 = h * f1(x + h/2, y1 + k2/2, y2 + m2/2)
        m3 = h * f2(x + h/2, y1 + k2/2, y2 + m2/2)
        
        k4 = h * f1(x + h, y1 + k3, y2 + m3)
        m4 = h * f2(x + h, y1 + k3, y2 + m3)
        
        y1 += (k1 + 2*k2 + 2*k3 + k4) / 6.0
        y2 += (m1 + 2*m2 + 2*m3 + m4) / 6.0
        x += h
        
    return y1, y2

exact_val = exact_y(1.0)
steps = [0.01, 0.001, 0.0001]

print(f"{'Шаг h':<10} | {'y(1) числовое':<18} | {'y\'(1) числовое':<18}")
print("-" * 48)

for h in steps:
    y1_calc, y2_calc = runge_kutta_4(h)
    err = abs(y1_calc - exact_val)
    print(f"{h:<10} | {y1_calc:<18.10f} | {y2_calc:<18.10f}")

print("-" * 48)
print(f"{'Точное':<10} | {exact_val:<18.10f} | {math.cos(1) - math.sin(1) + 0.5*math.e:<18.10f}")