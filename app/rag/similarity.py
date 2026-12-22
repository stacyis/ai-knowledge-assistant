import numpy as np

def cosine_similarity(first: list[float], second: list[float]) -> float:
    if not isinstance(first, np.ndarray) or not isinstance(second, np.ndarray):
        raise TypeError("Ожидается массив NumPy")
    if len(first) == 0 or len(second) == 0:
        raise ValueError("Вектора не должны быть пустыми")
    if not np.any(first) or not np.any(second):
        raise ValueError("Вектора не должны быть нулевыми")
    if len(first) != len(second):
        raise ValueError("Размерности векторов не совпадают.")
    if not np.isfinite(first).all() or not np.isfinite(second).all():
        raise ValueError("Все эмеленты входных массивов должны быть конечны")
    return (first @ second) / np.linalg.vector_norm(first) / np.linalg.vector_norm(second)