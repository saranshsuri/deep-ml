import numpy as np

def feature_scaling(data: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    standardized_data = []
    normalized_data = []

    mn = np.mean(data, axis=0)
    sd = np.std(data, axis=0)
    mi = np.min(data, axis=0)
    mx = np.max(data, axis=0)

    for i in data:
        x = []
        y = []

        for k, j in enumerate(i):
            x.append(round((j - mn[k]) / sd[k], 4))
            y.append(round((j - mi[k]) / (mx[k] - mi[k]), 4))

        standardized_data.append(x)
        normalized_data.append(y)

    return standardized_data, normalized_data