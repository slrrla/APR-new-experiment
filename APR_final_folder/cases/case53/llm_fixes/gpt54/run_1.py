import numpy as np
from scipy.linalg import expm

from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.opflow import I, X, Y, Z
from qiskit.quantum_info import Operator

# evolution time and operator
time = Parameter("t")
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# numeric value
value = 0.23

# build U = exp(-i * t * H)
H = op.to_matrix()
U = expm(-1j * value * H)

# create circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.unitary(Operator(U), range(op.num_qubits), label="exp(-itH)")

print(circuit.draw())
