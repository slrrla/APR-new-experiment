from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create a quantum circuit using EfficientSU2 with 1 qubit
circuit = EfficientSU2(1)

# Define a parameter to be used in the circuit
x = Parameter("x")

# Add a parameterized rotation (for example, RY) instead of setting global_phase
circuit.ry(x, 0)  # Applying a rotation around the Y-axis on qubit 0

# Assign a value to the parameter
circuit = circuit.assign_parameters({x: 0.001}, inplace=False)

# Print circuit parameters and the circuit
print(circuit.parameters)
print(circuit)