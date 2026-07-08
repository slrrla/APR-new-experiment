from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter
from qiskit.quantum_info import SparsePauliOp

# evolution time and operator we evolve
time = Parameter("t")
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

# bind time to some value and obtain matrix
value = 0.23
bound = circuit.assign_parameters({time: value})

print(bound.decompose())
