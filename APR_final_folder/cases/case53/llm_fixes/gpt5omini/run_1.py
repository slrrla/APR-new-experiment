
from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.opflow import I, X, Y, Z

# evolution operator (no parameter here)
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# numeric evolution time (bind before creating the gate/synthesis)
value = 0.23
synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=value, synthesis=synth)  # time is numeric now

# plug into circuit
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))

print(circuit.draw())
print(circuit.decompose())
