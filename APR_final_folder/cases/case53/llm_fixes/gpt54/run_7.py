from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.quantum_info import SparsePauliOp

# evolution time
time = Parameter("t")

# Use a Pauli operator representation compatible with PauliEvolutionGate synthesis
# Qubit order follows Qiskit's Pauli string convention.
op = SparsePauliOp.from_list([
    ("IXY", 1.0),
    ("IYX", 1.0),
    ("ZZI", -1.0),
])

# evolution gate
evo = PauliEvolutionGate(op, time=time, synthesis=MatrixExponential())

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time and decompose
value = 0.23
bound = circuit.assign_parameters({time: value})

print(bound.decompose())