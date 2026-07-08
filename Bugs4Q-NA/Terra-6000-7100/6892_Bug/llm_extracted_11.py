from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create a parameter for the global phase
x = Parameter("x")

# Create an EfficientSU2 circuit
circuit = EfficientSU2(1)

# Apply a phase gate to represent the global phase
circuit.rz(x, 0)  # Assume qubit 0 for the global phase

# Assign the parameter value
circuit = circuit.bind_parameters({x: 0.001})

# Print the parameters and the modified circuit
print(circuit.parameters)
print(circuit)