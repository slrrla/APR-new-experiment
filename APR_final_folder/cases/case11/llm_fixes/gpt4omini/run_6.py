from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create a parameter
x = Parameter("x")

# Create an EfficientSU2 circuit
circuit = EfficientSU2(1)

# Add a rotation gate to emulate a global phase
circuit.rz(x, 0)

# Assign a value to the parameter
circuit.assign_parameters({x: 0.001}, inplace=True)

# Output the parameters and the circuit
print(circuit.parameters)
print(circuit.draw())