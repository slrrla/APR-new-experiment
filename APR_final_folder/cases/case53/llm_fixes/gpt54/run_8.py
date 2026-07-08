from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter
from qiskit.quantum_info import SparsePauliOp, Operator

# evolution time and operator we evolve
time = Parameter("t")

# Qiskit Pauli strings are ordered left-to-right by qubit index in the label.
# The original Hamiltonian:
#   (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)
# becomes:
#   "IXY" + "IYX" - "ZZI"
op = SparsePauliOp.from_list([
    ("IXY", 1.0),
    ("IYX", 1.0),
    ("ZZI", -1.0),
])

# evolution gate
synth = SuzukiTrotter(reps=1)
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value
value = 0.23
bound = circuit.assign_parameters({time: value}, inplace=False)

print(bound.decompose())

# optional: obtain the unitary matrix
unitary = Operator(bound).data
print(unitary)