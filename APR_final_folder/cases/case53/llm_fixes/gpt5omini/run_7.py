
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.quantum_info import SparsePauliOp

# evolution time and operator we evolve
time = Parameter("t")
# build Hamiltonian as a SparsePauliOp (quantum_info object)
op = SparsePauliOp.from_list([("IXY", 1), ("IYX", 1), ("ZZI", -1)])

# evolution gate using MatrixExponential synthesizer
synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value and obtain matrix
value = 0.23
bound = circuit.bind_parameters({time: value})

print(bound.decompose())
