import numpy as np
from scipy.linalg import expm

from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.extensions import UnitaryGate
from qiskit.opflow import I, X, Y, Z
from qiskit.quantum_info import Operator

# evolution time and operator we evolve
time = Parameter("t")
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# Build the Hamiltonian matrix explicitly
H = Operator(op).data

# Create a parameterized circuit by rebuilding the unitary after binding
circuit = QuantumCircuit(op.num_qubits)

print("Parameterized circuit template:")
print(circuit.draw())

# bind time to some value and obtain matrix
value = 0.23

# U(t) = exp(-i t H)
U = expm(-1j * value * H)

# Append as a unitary gate
bound = QuantumCircuit(op.num_qubits)
bound.append(UnitaryGate(U, label=f"exp(-iHt), t={value}"), range(op.num_qubits))

print("\nBound circuit:")
print(bound.draw())

print("\nDecomposed circuit:")
print(bound.decompose())


  circuit.assign_parameters({time: value})