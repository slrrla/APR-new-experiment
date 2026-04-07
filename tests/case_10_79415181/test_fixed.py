import unittest
from qiskit import QuantumCircuit

class TestFixed(unittest.TestCase):
    def test_mpl_draw_returns_figure(self):
        """Fixed: draw('mpl') returns a matplotlib Figure object."""
        import matplotlib
        matplotlib.use('Agg')  # Non-interactive backend for testing

        qc = QuantumCircuit(2)
        qc.h(0)
        qc.cx(0, 1)

        figure = qc.draw('mpl')
        result_type = type(figure).__name__

        self.assertEqual(result_type, 'Figure',
            f"draw('mpl') should return Figure, got {result_type}")

if __name__ == '__main__':
    unittest.main(argv=[''])
