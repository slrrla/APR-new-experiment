
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.quantum_info import SparsePauliOp

# evolution time and operator we evolve
time = Parameter("t")

# build Hamiltonian with qiskit.quantum_info SparsePauliOp (3 qubits)
# strings correspond to qubit-ordered paulis: e.g. 'IXY' means qubit0=I, qubit1=X, qubit2=Y
pauli_terms = [('IXY', 1.0), ('IYX', 1.0), ('ZZI', -1.0)]
op = SparsePauliOp.from_list(pauli_terms)

# evolution gate using MatrixExponential synthesizer
synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value and obtain matrix (or decompose concrete circuit)
value = 0.23
bound = circuit.bind_parameters({time: value})  # or .bind_parameters([value])
print(bound.decompose())
