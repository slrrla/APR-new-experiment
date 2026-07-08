import numpy as np
from scipy.linalg import expm

from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import UnitaryGate
from qiskit.opflow import I, X, Y, Z
from qiskit.quantum_info import Operator

# evolution time parameter
time = Parameter("t")

# Pauli operator on 3 qubits
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# Build a parameterized circuit placeholder
circuit = QuantumCircuit(op.num_qubits, name="evolution")

# bind time numerically first
value = 0.23

# Convert opflow operator to matrix and construct U = exp(-i * t * H)
H = Operator(op).data
U = expm(-1j * value * H)

# Append as a unitary gate
evo_gate = UnitaryGate(U, label=f"exp(-iHt), t={value}")
circuit.append(evo_gate, range(op.num_qubits))

print(circuit.draw())
print(circuit.decompose())