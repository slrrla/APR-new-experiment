from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp

# evolution time
time = Parameter("t")

# Hamiltonian as a SparsePauliOp
op = SparsePauliOp.from_list([
    ("XYI", 1.0),
    ("YXI", 1.0),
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
bound = circuit.bind_parameters({time: value})

print(bound.decompose())