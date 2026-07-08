
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.quantum_info import SparsePauliOp

time = Parameter("t")

# build the Hamiltonian as a Pauli-sum in a supported form
# coefficients and labels correspond to I X Y, I Y X and Z Z I
pauli_list = [("IXY", 1.0), ("IYX", 1.0), ("ZZI", -1.0)]
hamiltonian = SparsePauliOp.from_list(pauli_list)

# create evolution gate with MatrixExponential synthesizer
synth = MatrixExponential()
evo = PauliEvolutionGate(hamiltonian, time=time, synthesis=synth)

# plug into circuit and bind parameter
circuit = QuantumCircuit(hamiltonian.num_qubits)
circuit.append(evo, range(hamiltonian.num_qubits))

value = 0.23
bound = circuit.bind_parameters({time: value})

# now safe to decompose / transpile / run
print(bound.decompose())
