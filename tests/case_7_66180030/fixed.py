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

# FIX: Use equiv() to check if states are equivalent up to global phase
are_equivalent = sv1.equiv(sv2)
are_identical = np.allclose(sv1.data, sv2.data)

print(f"Statevectors identical: {are_identical}")   # False
print(f"Equivalent (up to phase): {are_equivalent}") # True
print(f"sv1: {sv1.data}")
print(f"sv2: {sv2.data}")
