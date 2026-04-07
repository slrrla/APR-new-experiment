import numpy as np
from cmath import sqrt

zero_qubit = np.matrix([[1.+0.j], [0.+0.j]])
one_qubit = np.matrix([[0.+0.j], [1.+0.j]])

def superposition_buggy(percentage, basis=(zero_qubit, one_qubit)):
    # BUG: using percentage and cmath.sqrt
    p = sqrt(percentage / 100)
    q = sqrt(1 - p * p)
    q1 = p * basis[0] + q * basis[1]
    return q1

# Works for real percentage
result = superposition_buggy(50)
print(result)

# Fails / produces invalid state for complex input
result = superposition_buggy(50j)
print(result)
