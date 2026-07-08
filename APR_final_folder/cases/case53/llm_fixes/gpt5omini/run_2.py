
from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.opflow import I, X, Y, Z

# use a numeric time (not a Parameter) when you want to synthesize/decompose
time_value = 0.23
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time_value, synthesis=synth)

circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))

# now decompose / synthesize works because the gate holds a numeric time
print(circuit.decompose())
