import unittest
from qiskit import QuantumCircuit

class TestBuggy(unittest.TestCase):
    def test_default_draw_returns_text(self):
        """Buggy: draw() without args returns text, not a figure."""
        qc = QuantumCircuit(2)
        qc.h(0)
        qc.cx(0, 1)

        result = qc.draw()
        result_type = type(result).__name__

        # Default draw returns TextDrawing, not a matplotlib Figure
        self.assertNotEqual(result_type, 'Figure',
            "Default draw() should not return matplotlib Figure")

if __name__ == '__main__':
    unittest.main(argv=[''])
