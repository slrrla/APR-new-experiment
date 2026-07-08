from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.quantum_info import SparsePauliOp

time = Parameter("t")

# Use SparsePauliOp instead of opflow
op = SparsePauliOp.from_list([
    ("IXY", 1.0),
    ("IYX", 1.0),
    ("ZZI", -1.0),
])

synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

value = 0.23
bound = circuit.bind_parameters({time: value})

print(bound.decompose())
