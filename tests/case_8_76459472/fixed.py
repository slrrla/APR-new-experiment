import numpy as np
from math import sqrt

zero_qubit = np.matrix([[1.+0.j], [0.+0.j]])
one_qubit = np.matrix([[0.+0.j], [1.+0.j]])

def superposition_fixed(alfa=complex(sqrt(0.5), 0), basis=(zero_qubit, one_qubit)):
    # FIX: work with amplitude coefficient (complex), use modules
    assert abs(alfa) <= 1.0, "Module of coefficient must be <= 1"

    alfa_mod = abs(alfa)
    if alfa_mod >= 0.9999999:
        beta = 0. + 0.j
    elif alfa_mod <= 0.0000001:
        beta = 1. + 0.j
    else:
        beta_mod = sqrt(1 - alfa_mod ** 2)
        beta = (beta_mod / alfa_mod) * alfa.conjugate()

    q1 = alfa * basis[0] + beta * basis[1]
    return q1

result = superposition_fixed(complex(sqrt(0.5), 0))
print(result)
