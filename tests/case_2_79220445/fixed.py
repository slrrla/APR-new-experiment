from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np

# User wants: psi = 1/sqrt(2) * (|011> - |100>)
qc = QuantumCircuit(3)
qc.h(0)
qc.x(1)
qc.cx(0, 1)
qc.cx(1, 2)
qc.z(0)

# FIX: reverse bits to match textbook (MSB) ordering
qc_reversed = qc.reverse_bits()
sv = Statevector.from_instruction(qc_reversed)
print(sv)
