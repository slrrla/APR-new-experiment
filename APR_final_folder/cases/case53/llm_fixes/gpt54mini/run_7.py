from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp
from qiskit.synthesis import SuzukiTrotter

# evolution time
time = Parameter("t")

# Define the Hamiltonian as a SparsePauliOp
# Qiskit Pauli labels are little-endian: rightmost char acts on qubit 0
op = SparsePauliOp.from_list([
    ("XYI", 1.0),
    ("YXI", 1.0),
    ("IZZ", -1.0),
])

# Use a supported synthesis method
synth = SuzukiTrotter(reps=1)

# evolution gate
evo = PauliEvolutionGate(op, time=time, synthesis=synth)

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
print(circuit.draw())

# bind time to some value
value = 0.23
bound = circuit.assign_parameters({time: value}, inplace=False)

print(bound.decompose())