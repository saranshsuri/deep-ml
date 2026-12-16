import numpy as np
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    dist = 0
    for i in range(len(a)):
        dist += ((a[i]-b[i])**2)
    dist = dist**(1/2)
    return dist
