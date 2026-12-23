import numpy as np

def cosine_similarity(first: list[float], second: list[float]) -> float:
    if not isinstance(first, list) or not isinstance(second, list):
        raise TypeError("Ожидается массив ")
    
    if len(first) == 0 or len(second) == 0:
        raise ValueError("Вектора не должны быть пустыми")
    
    if not np.any(first) or not np.any(second):
        raise ValueError("Вектора не должны быть нулевыми")
    
    if not np.isfinite(first).all() or not np.isfinite(second).all():
        raise ValueError("Все эмеленты входных массивов должны быть конечны")
    
    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    if first.ndim != 1 or second.ndim != 1:
        raise ValueError("Ожидаются одномерные векторы")
    
    if first.shape != second.shape:
        raise ValueError("Размеры векторов не совпадают")
    
    return (first @ second) / np.linalg.vector_norm(first) / np.linalg.vector_norm(second)