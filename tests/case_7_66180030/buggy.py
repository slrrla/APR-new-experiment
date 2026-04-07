from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np

# Circuit 1: empty (should give [1, 0])
circ1 = QuantumCircuit(1)

# Circuit 2: X-H-X-H-X (gives [-1, 0] due to global phase)
circ2 = QuantumCircuit(1)
circ2.x(0)
circ2.h(0)
circ2.x(0)
circ2.h(0)
circ2.x(0)

sv1 = Statevector.from_instruction(circ1)
sv2 = Statevector.from_instruction(circ2)

# BUG: User thinks they are the same because visualization looks identical
# But statevectors are actually different!
are_equal = np.allclose(sv1.data, sv2.data)
print(f"States equal: {are_equal}")  # False! But visualization showed same
