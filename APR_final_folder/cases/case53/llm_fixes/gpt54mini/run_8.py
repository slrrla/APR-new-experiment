from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp

# evolution time
time = Parameter("t")

# Hamiltonian as a SparsePauliOp (preferred supported form)
# Qiskit uses little-endian Pauli string ordering.
op = SparsePauliOp.from_list([
    ("XYI", 1.0),
    ("YXI", 1.0),
    ("IZZ", -1.0),
])

# evolution gate
evo = PauliEvolutionGate(op, time=time)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to a value
value = 0.23
bound = circuit.bind_parameters({time: value})

# decompose and inspect
print(bound.decompose())

# optional: obtain unitary matrix
# from qiskit.quantum_info import Operator
# print(Operator(bound).data)