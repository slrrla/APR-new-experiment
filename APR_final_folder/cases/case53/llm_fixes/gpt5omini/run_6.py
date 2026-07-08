
from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.opflow import I, X, Y, Z

# operator (no Parameter in synthesis path)
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

# numeric evolution time
value = 0.23

# synthesizer requires numeric time
synth = MatrixExponential()
evo_synth = PauliEvolutionGate(op, time=value, synthesis=synth)

circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo_synth, range(op.num_qubits))
print(circuit.decompose())
