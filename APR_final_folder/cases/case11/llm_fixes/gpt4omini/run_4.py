from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2
from qiskit.circuit import PhaseGate

# Create the EfficientSU2 circuit
circuit = EfficientSU2(1)

# Define a parameter
x = Parameter("x")

# Apply a PhaseGate with the parameter x to achieve the desired global phase effect
circuit.append(PhaseGate(x), [0])  # Apply phase gate to the first qubit

# Assign a value to the parameter
circuit = circuit.bind_parameters({x: 0.001})

# Output the parameters and the circuit
print(circuit.parameters)
print(circuit)