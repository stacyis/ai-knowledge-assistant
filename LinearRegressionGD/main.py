import numpy as np

from linear_regression import LinearRegressionGD
from metrics import mae, mse, rmse

def main() -> None:
    X_train = np.array([
        [0, 0],
        [1, 0],
        [0, 1],
        [1, 1],
        [2, 0],
        [0, 2]
        ], dtype=float)
    
    y_train = np.array([2, 5, 6, 9, 8, 10], dtype=float)
    X_test = np.array([
        [2, 1],
        [1, 2],
        [2, 2],
        [3, 1]
    ], dtype=float)

    y_test = np.array([12.5, 12.7, 16.2, 14.6], dtype=float)
    huinya = LinearRegressionGD(0.05, 2000)
    huinya.fit(X_train, y_train)
    y_pred = huinya.predict(X_test)

    print("Веса:",huinya.weights)
    print("Свободная", huinya.bias)

    print("Нулевая потеря", huinya.loss_history[0])
    print("Первая потеря", huinya.loss_history[1])
    print("Последняя потеря", huinya.loss_history[-1])

    print("Предсказания для тестов: ", y_pred)

    print("MAE:", mae(y_test, y_pred))
    print("MSE:", mse(y_test, y_pred))
    print("RMSE:", rmse(y_test, y_pred))

if __name__ == "__main__":
    main()