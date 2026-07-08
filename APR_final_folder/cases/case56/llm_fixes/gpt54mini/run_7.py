from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.quantum_info import SparsePauliOp
from qiskit.opflow import PauliTrotterEvolution, Suzuki

time = 11.0

# Define the Hamiltonian as a Pauli operator
# Note: Pauli strings are ordered little-endian in Qiskit.
H = SparsePauliOp.from_list([
    ("XXX", 1.0),
    ("ZZZ", 1.0),
])

# Build evolution using the opflow evolution primitive in a supported way
evo = PauliTrotterEvolution(trotter_mode=Suzuki(order=1))
U1 = evo.convert(time * H)
print(U1)

# Parameterized version
t = Parameter("t")
U2 = evo.convert(t * H)
U2_t = U2.assign_parameters({t: time})
print(U2_t)