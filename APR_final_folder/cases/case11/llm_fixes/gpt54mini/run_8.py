from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)

# Set a numeric global phase directly
circuit.global_phase = 0.001

print(circuit.parameters)
print(circuit.global_phase)