from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")

circuit.global_phase = x
circuit.assign_parameters({}, inplace=True)  # optional: bind normal gate parameters if needed
circuit.global_phase = 0.001

print(circuit.parameters)
print(circuit.global_phase)
