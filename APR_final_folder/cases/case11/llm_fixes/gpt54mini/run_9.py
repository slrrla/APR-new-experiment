from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)

# Use a numeric global phase directly instead of a symbolic Parameter.
circuit.global_phase = 0.001

print(circuit.parameters)
print(circuit.global_phase)