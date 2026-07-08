
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.quantum_info import SparsePauliOp

# evolution time and operator we evolve
time = Parameter("t")
# build the Hamiltonian as a SparsePauliOp (strings correspond to qubit order)
paulis = [("IXY", 1.0), ("IYX", 1.0), ("ZZI", -1.0)]
op = SparsePauliOp.from_list(paulis)

# evolution gate (synthesis uses MatrixExponential)
synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to a value and then decompose (synthesizer now has a concrete operator/time)
value = 0.23
bound = circuit.bind_parameters({time: value})
print(bound.decompose())
