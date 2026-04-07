import unittest
import numpy as np
from cmath import sqrt as csqrt

class TestBuggy(unittest.TestCase):
    def test_complex_input_invalid_state(self):
        """Buggy: complex percentage produces non-normalized quantum state."""
        zero_qubit = np.matrix([[1.+0.j], [0.+0.j]])
        one_qubit = np.matrix([[0.+0.j], [1.+0.j]])

        def superposition_buggy(percentage, basis=(zero_qubit, one_qubit)):
            p = csqrt(percentage / 100)
            q = csqrt(1 - p * p)
            return p * basis[0] + q * basis[1]

        result = superposition_buggy(50j)
        # Check if state is normalized (|a|^2 + |b|^2 should = 1)
        norm = float(np.abs(result[0,0])**2 + np.abs(result[1,0])**2)
        self.assertFalse(abs(norm - 1.0) < 0.001,
            f"Buggy version with complex input should produce non-normalized state, got norm={norm}")

if __name__ == '__main__':
    unittest.main(argv=[''])
