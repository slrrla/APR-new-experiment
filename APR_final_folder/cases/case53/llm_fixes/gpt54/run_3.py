from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.opflow import I, X, Y, Z

# numeric evolution time
value = 0.23

# operator
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# build evolution gate with numeric time
evo = PauliEvolutionGate(op, time=value, synthesis=MatrixExponential())

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))

print(circuit.draw())
print(circuit.decompose())
