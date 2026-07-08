from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import MatrixExponential
from qiskit.opflow import I, X, Y, Z

time_value = 0.23
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)

synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time_value, synthesis=synth)

circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))

# Now decomposition/synthesis will work because time is numeric:
print(circuit.decompose())
