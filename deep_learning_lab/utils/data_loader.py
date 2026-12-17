import numpy as np

def make_windows(series, window, horizon):
    X, Y = [], []
    for i in range(window, len(series) - horizon + 1):
        X.append(series[i - window:i])
        Y.append(series[i:i + horizon])
    
    return np.array(X), np.array(Y)
