import numpy as np

A = np.array([
    [0.31, -0.05,  0.05, -0.27], 
    [0.12,  0.26, -0.19, -0.17], 
    [0.12, -0.13, -0.65, -0.07], 
    [0.18,  0.00,  0.56, -0.28]  
])

b = np.array([-0.16, -1.23, 0.48, -0.31])

def f(A, b, eps=0.0001, max_steps=100):
    n = len(b)
    x = np.zeros(n)  # Начальное приближение x=0
    
    print(f"{'Итер.':<7} | {'x1':<10} | {'x2':<10} | {'x3':<10} | {'x4':<10}")
    print("-" * 65)

    for step in range(1, max_steps + 1):
        x_new = np.zeros(n)
        for i in range(n):
            # Сумма коэффициентов * x (кроме диагонального)
            s = sum(A[i][j] * x[j] for j in range(n) if i != j)
            x_new[i] = (b[i] - s) / A[i][i]
        
        # Вывод текущего шага
        print(f"{step:<7} | {x_new[0]:.6f} | {x_new[1]:.6f} | {x_new[2]:.6f} | {x_new[3]:.6f}")
        
        # Проверка точности (норма разности)
        if np.linalg.norm(x_new - x, ord=np.inf) < eps:
            print("-" * 65)
            print(f"Точность достигнута на {step} итерации.")
            return x_new
        
        x = x_new
    return x

solution = f(A, b)
print(f"Приближенное решение: {solution}")