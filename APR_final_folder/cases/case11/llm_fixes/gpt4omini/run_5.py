from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2
from qiskit.circuit import PhaseGate

# Create a parameter for the phase
x = Parameter("x")

# Create the circuit with an EfficientSU2 layer
circuit = EfficientSU2(1)

# Apply a PhaseGate to represent the global phase
phase_gate = PhaseGate(x)
circuit.append(phase_gate, [])

# Assign the parameter value to the phase gate
circuit.assign_parameters({x: 0.001}, inplace=True)

# Print the parameters and the phase gate
print(circuit.parameters)
print(circuit)