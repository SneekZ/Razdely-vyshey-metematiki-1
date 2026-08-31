import math

def simple_iteration(phi, x0, tol=0.0001, max_iter=100):
    """
    Решает уравнение x = phi(x) методом простой итерации.
    """
    x_curr = x0
    for i in range(1, max_iter + 1):
        x_next = phi(x_curr)
        diff = abs(x_next - x_curr)
        print(f"Итерация {i:2d}: x = {x_next:.6f}, |x_k+1 - x_k| = {diff:.6f}")
        
        if diff < tol:
            return x_next, i
        x_curr = x_next
        
    raise ValueError("Превышено максимальное число итераций")

# 1. Поиск отрицательного корня (x ≈ -0.8759)
phi_neg = lambda x: -math.acos((x + 6) / 8)
print("=== Поиск отрицательного корня ===")
root_neg, steps_neg = simple_iteration(phi_neg, x0=-1.5)
print(f"Корень: {root_neg:.4f} (найден за {steps_neg} шагов)\n")

# 2. Поиск положительного корня (x ≈ 0.6358)
phi_pos = lambda x: math.acos((x + 6) / 8)
print("=== Поиск положительного корня ===")
root_pos, steps_pos = simple_iteration(phi_pos, x0=1.0)
print(f"Корень: {root_pos:.4f} (найден за {steps_pos} шагов)")