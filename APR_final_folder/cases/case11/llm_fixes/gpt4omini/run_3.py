from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create an EfficientSU2 circuit with 1 qubit
circuit = EfficientSU2(1)

# Define a parameter
x = Parameter("x")

# Apply a parameterized Rz gate to introduce the parameter into the circuit
circuit.rz(x, 0)

# Assign a value to the parameter
circuit.assign_parameters({x: 0.001}, inplace=True)

# Print the parameters and the circuit
print(circuit.parameters)
print(circuit)