import random
import math


def user_defined_function(X, y, test_size=0.2, random_state=None, shuffle=True):
    """
    Returns: X_train, X_test, y_train, y_test
    """
    if len(X) != len(y):
        raise ValueError("X and y must have the same length.")

    n = len(X)

    if isinstance(test_size, float):
        if not (0 < test_size < 1):
            raise ValueError("test_size as float must be between 0 and 1.")
        test_count = math.ceil(n * test_size)
    elif isinstance(test_size, int):
        if not (0 < test_size < n):
            raise ValueError("test_size as int must be between 1 and n-1.")
        test_count = test_size
    else:
        raise TypeError("test_size must be float or int.")

    indices = list(range(n))
    if shuffle:
        random.seed(random_state)
        random.shuffle(indices)

    test_idx = indices[:test_count]
    train_idx = indices[test_count:]

    X_train = [X[i] for i in train_idx]
    X_test = [X[i] for i in test_idx]
    y_train = [y[i] for i in train_idx]
    y_test = [y[i] for i in test_idx]

    return X_train, X_test, y_train, y_test