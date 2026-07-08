from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

# Build the circuit
circuit = EfficientSU2(1)

# If you want a symbolic value, keep it separate and bind it manually
x = Parameter("x")
bound_x = 0.001

# Assign the global phase numerically
circuit.global_phase = bound_x

print(circuit.parameters)   # Parameters from EfficientSU2 only
print(circuit.global_phase) # 0.001


from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
param_map = {p: 0.0 for p in circuit.parameters}
circuit.assign_parameters(param_map, inplace=True)

circuit.global_phase = 0.001

print(circuit.parameters)
print(circuit.global_phase)