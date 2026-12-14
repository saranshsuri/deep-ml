import math
import numpy as np

def sigmoid(x):
    x = np.asarray(x, dtype=np.float64)
    return 1.0 / (1.0 + np.exp(-x))

def single_neuron_model(features, labels, weights, bias):
    probabilities = []

    for i in features:
        prod = np.dot(i, weights)
        s = prod + bias
        out = sigmoid(s)
        probabilities.append(float(out))

    mse = np.mean((np.array(probabilities) - np.array(labels)) ** 2)

    return probabilities, float(mse)