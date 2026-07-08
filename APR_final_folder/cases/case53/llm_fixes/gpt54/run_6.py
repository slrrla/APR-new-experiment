op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)


from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.quantum_info import SparsePauliOp

# evolution time and operator we evolve
time = Parameter("t")

# H = IXY + IYX - ZZI
# Qiskit Pauli labels are ordered left-to-right by qubit index in the label string.
op = SparsePauliOp.from_list([
    ("IXY", 1.0),
    ("IYX", 1.0),
    ("ZZI", -1.0),
])

# evolution gate
synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value
value = 0.23
bound = circuit.assign_parameters({time: value})

# decompose / synthesize the evolution gate
print(bound.decompose())