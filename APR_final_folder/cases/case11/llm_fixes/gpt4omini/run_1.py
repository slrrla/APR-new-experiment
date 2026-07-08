from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create a parameter for rotation
x = Parameter("x")

# Create the quantum circuit
circuit = EfficientSU2(1)

# Add a rotation gate with parameter x
circuit.rz(x, 0)

# Assign a value to the parameter
circuit.assign_parameters({x: 0.001}, inplace=True)

# Print the parameters and the circuit
print(circuit.parameters)
print(circuit)