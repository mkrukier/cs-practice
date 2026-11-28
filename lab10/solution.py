import numpy as np

# Создаёт таблицу указанной формы из чисел от 0 по порядку.
def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()

# Возвращает прямоугольный фрагмент матрицы обычным срезом.
def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, 
              column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

# В независимой копии заменяет прямоугольный срез одним значением.
def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, 
                      column_start: int, column_stop: int, value: float) -> list[list[float]]:
    arr = np.array(matrix).copy()  # Сначала делаем копию, чтобы не менять входную матрицу
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

# Умножает матрицу на вектор через оператор @.
def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    A = np.array(matrix)
    v = np.array(vector)
    return (A @ v).tolist()

# Матричное произведение left @ right.
def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    L = np.array(left)
    R = np.array(right)
    return (L @ R).tolist()

# Транспонирует матрицу: строки становятся столбцами.
def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.array(matrix)
    return arr.T.tolist()

# Решает квадратную систему matrix @ x = vector через np.linalg.solve.
def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    A = np.array(matrix)
    b = np.array(vector)
    x = np.linalg.solve(A, b)
    # Округляем до 6 знаков, как требуется в условии для дробных результатов
    return np.round(x, 6).tolist()

# Усредняет последнюю ось тензора (axis=-1).
def tensor_channel_mean(tensor: list) -> list:
    arr = np.array(tensor)
    return np.mean(arr, axis=-1).tolist()

# Возвращает евклидово расстояние через np.linalg.norm.
def point_distance(first: list[float], second: list[float]) -> float:
    p1 = np.array(first)
    p2 = np.array(second)
    dist = np.linalg.norm(p1 - p2)
    # Округляем до 6 знаков
    return float(np.round(dist, 6))
