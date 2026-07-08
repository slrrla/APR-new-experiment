from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")

# Set a parameterized global phase
circuit.global_phase = x

# Bind parameters by using the returned circuit rather than inplace mutation
bound_circuit = circuit.assign_parameters({x: 0.001}, inplace=False)

print(bound_circuit.parameters)
print(bound_circuit.global_phase)