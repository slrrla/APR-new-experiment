from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create a quantum circuit with a single qubit
circuit = EfficientSU2(1)

# Define a parameter for the global phase
x = Parameter("x")

# Apply a phase gate to achieve the desired global phase effect
circuit.append(circuit.u1(x, 0), [0])

# Assign a value to the parameter
circuit = circuit.bind_parameters({x: 0.001})

# Print the parameters and the circuit
print(circuit.parameters)
print(circuit)