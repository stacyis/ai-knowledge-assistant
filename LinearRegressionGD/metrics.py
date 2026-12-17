import numpy as np
from numpy.typing import NDArray

def mae(
    y: NDArray[np.float64],
    y_pred: NDArray[np.float64]
) -> float:

    return float(np.mean(np.abs(y - y_pred)))

def mse(
    y: NDArray[np.float64],
    y_pred: NDArray[np.float64]
) -> float:

    return float(np.mean((y - y_pred) ** 2))

def rmse(
    y: NDArray[np.float64],
    y_pred: NDArray[np.float64]
) -> float:

    return float(np.sqrt(mse(y, y_pred)))