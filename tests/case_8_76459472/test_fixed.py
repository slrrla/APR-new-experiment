import unittest
import numpy as np
from math import sqrt

class TestFixed(unittest.TestCase):
    def test_real_coefficient_normalized(self):
        """Fixed: real coefficient produces normalized quantum state."""
        zero_qubit = np.matrix([[1.+0.j], [0.+0.j]])
        one_qubit = np.matrix([[0.+0.j], [1.+0.j]])

        def superposition_fixed(alfa=complex(sqrt(0.5), 0), basis=(zero_qubit, one_qubit)):
            assert abs(alfa) <= 1.0
            alfa_mod = abs(alfa)
            if alfa_mod >= 0.9999999:
                beta = 0.+0.j
            elif alfa_mod <= 0.0000001:
                beta = 1.+0.j
            else:
                beta_mod = sqrt(1 - alfa_mod**2)
                beta = (beta_mod / alfa_mod) * alfa.conjugate()
            return alfa * basis[0] + beta * basis[1]

        result = superposition_fixed(complex(sqrt(0.5), 0))
        norm = float(np.abs(result[0,0])**2 + np.abs(result[1,0])**2)
        self.assertAlmostEqual(norm, 1.0, places=5,
            msg="Fixed version should produce normalized state")

    def test_rejects_invalid_coefficient(self):
        """Fixed: coefficient with |alfa| > 1 should be rejected."""
        zero_qubit = np.matrix([[1.+0.j], [0.+0.j]])
        one_qubit = np.matrix([[0.+0.j], [1.+0.j]])

        def superposition_fixed(alfa=complex(sqrt(0.5), 0), basis=(zero_qubit, one_qubit)):
            assert abs(alfa) <= 1.0
            return alfa * basis[0]

        with self.assertRaises(AssertionError):
            superposition_fixed(complex(2.0, 0))

if __name__ == '__main__':
    unittest.main(argv=[''])
