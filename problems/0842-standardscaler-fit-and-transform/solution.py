
import numpy as np

def standard_scaler(X_train: np.ndarray, X_test: np.ndarray) -> np.ndarray:

    # FIT: Calculate parameters using training data
    mean = np.mean(X_train, axis=0)
    std = np.std(X_train, axis=0 , ddof=0)
    std = np.where(std == 0, 1.0, std)

    # TRANSFORM: Apply training parameters to test data
    X_test_scaled = (X_test - mean) / std

    return X_test_scaled
