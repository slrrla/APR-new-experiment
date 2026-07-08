from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create a parameter and a circuit
x = Parameter("x")
circuit = EfficientSU2(1)

# Assign a numeric value to global_phase using the parameter
circuit.global_phase = x.bind_parameters({x: 0.001})

# Evaluate the parameter and set the global phase correctly
circuit.global_phase = 0.001

# Print parameters and global phase
print(circuit.parameters)
print(circuit.global_phase)