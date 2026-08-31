import math


def simple_iteration(phi, x0, tol=0.01, max_iter=100):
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

# Поиск корня (x ≈ -2.4744)
phi_cube = lambda x: -math.pow(x**2 + 9, 1 / 3)

print("=== Поиск корня ===")
root, steps = simple_iteration(phi_cube, x0=-2.5, tol=0.01)
print(f"Корень: {root:.4f} (найден за {steps} шагов)")