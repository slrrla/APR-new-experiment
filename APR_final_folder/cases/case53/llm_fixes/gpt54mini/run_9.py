from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp, Operator

# evolution time
time = Parameter("t")

# Use SparsePauliOp instead of legacy opflow
# Qiskit Pauli labels are ordered left-to-right on qubits [q_{n-1}, ..., q_0]
op = SparsePauliOp.from_list([
    ("IXY", 1.0),
    ("IYX", 1.0),
    ("ZZI", -1.0),
])

# evolution gate
evo = PauliEvolutionGate(op, time=time)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value
value = 0.23
bound = circuit.assign_parameters({time: value})

# decompose and/or get unitary
print(bound.decompose())
unitary = Operator(bound).data
print(unitary)