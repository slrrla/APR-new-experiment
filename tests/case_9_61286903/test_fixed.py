import unittest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import MCXGate
from qiskit.quantum_info import Statevector

class TestFixed(unittest.TestCase):
    def test_mcx_gate_quantum_control(self):
        """Fixed: MCXGate provides proper quantum-controlled operation."""
        qc = QuantumCircuit(3)
        # Set control qubits to |10> (q0=0, q1=1)
        qc.x(1)
        qc.append(MCXGate(2, ctrl_state='10'), [0, 1, 2])

        sv = Statevector.from_instruction(qc)
        probs = sv.probabilities_dict()

        # |10> control state should trigger X on target
        # Initial: |010> (q1=1), after MCX: target flips → |110>
        self.assertIn('110', probs)
        self.assertAlmostEqual(probs.get('110', 0), 1.0, places=5)

    def test_mcx_gate_no_trigger(self):
        """Fixed: MCXGate does NOT trigger when control state doesn't match."""
        qc = QuantumCircuit(3)
        # Set control qubits to |11> (both q0=1, q1=1)
        qc.x(0)
        qc.x(1)
        # ctrl_state='10' means trigger on q0=0,q1=1 → should NOT trigger
        qc.append(MCXGate(2, ctrl_state='10'), [0, 1, 2])

        sv = Statevector.from_instruction(qc)
        probs = sv.probabilities_dict()

        # Should stay |011> (target not flipped)
        self.assertIn('011', probs)
        self.assertAlmostEqual(probs.get('011', 0), 1.0, places=5)

if __name__ == '__main__':
    unittest.main(argv=[''])
