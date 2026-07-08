from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

# Create the ansatz
circuit = EfficientSU2(1)

# Bind the ansatz parameters if desired
bound = circuit.assign_parameters(
    {p: 0.0 for p in circuit.parameters},
    inplace=False
)

# Set global phase directly to a numeric value
bound.global_phase = 0.001

print(bound.parameters)     # Should no longer include ansatz params if all were bound
print(bound.global_phase)   # 0.001


from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
circuit.global_phase = 0.001

print(circuit.parameters)
print(circuit.global_phase)