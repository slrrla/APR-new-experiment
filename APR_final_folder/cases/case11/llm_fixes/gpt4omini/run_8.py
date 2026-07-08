from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create a parameter
x = Parameter("x")

# Create a quantum circuit with an EfficientSU2 layer
circuit = EfficientSU2(1, parameters=[x])

# Assign a value to the parameter
circuit.assign_parameters({x: 0.001}, inplace=True)

print(circuit.parameters)
print(circuit)