from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2
from qiskit.circuit import PhaseGate

# Create a quantum circuit with the EfficientSU2 architecture
circuit = EfficientSU2(1)

# Define the parameter
x = Parameter("x")

# Apply a phase gate to represent the global phase
circuit.append(PhaseGate(x), [0])  # Apply the phase gate to the first qubit

# Assign the parameter value
circuit = circuit.bind_parameters({x: 0.001})

# Print the parameters and the circuit
print(circuit.parameters)
print(circuit)  # Display the circuit to see the phase gate