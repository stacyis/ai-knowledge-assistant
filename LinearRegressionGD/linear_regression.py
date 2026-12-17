import numpy as np
from numpy.typing import NDArray

class LinearRegressionGD:
    def __init__(self, learning_rate: float, iterations: int) -> None:
        if learning_rate <= 0:
            raise ValueError("Скорость обучения должна быть больше нуля")
        if not np.isfinite(learning_rate):
            raise ValueError("Скорость обучения должна быть конечна")
        if type(iterations) is not int:
            raise TypeError("Количество итераций должно быть целым")
        if iterations <= 0:
            raise ValueError("Ситераций должно быть больше нуля")
        self.learning_rate = learning_rate
        self.iterations = iterations

        self.weights: NDArray[np.float64] | None = None
        self.bias: float = 0.0

        self.loss_history = np.empty(0)

    @staticmethod
    def _loss(
        y: NDArray[np.float64], 
        y_pred: NDArray[np.float64]) -> float:
        return float(np.mean((y_pred - y)**2)/2)

    @staticmethod
    def _gradient(
        X: NDArray[np.float64],
        error: NDArray[np.float64]
    ) -> tuple[NDArray[np.float64], float]:
        n = len(error)

        dw = X.T @ error / n
        db = float(np.mean(error))

        return dw, db

    def fit(self,
            x: NDArray[np.float64],
            y: NDArray[np.float64]) -> None:
        
        if not isinstance(x, np.ndarray):
            raise TypeError("Ожидается массив NumPy")
        if x.ndim != 2:
            raise ValueError(f"Ожидается двумерный массив, получена форма {x.shape}")
        if not isinstance(y, np.ndarray):
            raise TypeError("Ожидается массив NumPy")
        if y.ndim != 1:
            raise ValueError(f"Ожидается одномерный массив, получена форма {y.shape}")
        n_samples, n_features = x.shape
        if n_samples != len(y):
            raise ValueError("Массивы x и y не по размерчику друг другу")
        if not np.isfinite(x).all() or not np.isfinite(y).all():
            raise ValueError("Все эмеленты входных массивов должны быть конечны")

        self.weights = np.zeros(n_features)
        self.bias = 0.0

        self.loss_history = np.zeros(self.iterations + 1)

        for i in range(self.iterations):
            y_pred = self.predict(x)

            error = y_pred - y

            self.loss_history[i] = self._loss(y, y_pred)

            dw, db = self._gradient(x, error)

            self.weights -= self.learning_rate*dw
            self.bias -= self.learning_rate * db

        self.loss_history[-1] = self._loss(y, self.predict(x))

    def predict(self, x: NDArray[np.float64]) -> NDArray[np.float64]:
        if self.weights is None:
            raise RuntimeError("Модель не обучена")
        if x.ndim != 2:
            raise ValueError(f"Ожидается двумерный массив, получена форма {x.shape}")
        rows, cols = self.weights.shape
        n_samples, n_features = x.shape
        if rows != n_features:
            raise ValueError("Весов и признаков не одинаково")

        return x @ self.weights + self.bias