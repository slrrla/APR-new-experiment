x = Parameter("x")
circuit.global_phase = x


from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

# Create the ansatz
circuit = EfficientSU2(1)

# Symbolic parameter for phase
x = Parameter("x")

# If you want a parameterized value conceptually, resolve it yourself first
phase_value = 0.001

# Set the global phase numerically
circuit.global_phase = phase_value

print(circuit.parameters)    # Only ansatz parameters remain
print(circuit.global_phase)  # 0.001


from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
circuit.global_phase = 0.001

# Example: bind all ansatz parameters to 0
param_map = {p: 0.0 for p in circuit.parameters}
circuit.assign_parameters(param_map, inplace=True)

print(circuit.parameters)
print(circuit.global_phase)