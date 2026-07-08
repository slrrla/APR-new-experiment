from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")

# Assign symbolic global phase
circuit.global_phase = x

# Bind parameters on a copy, then set the global phase numerically
bound_circuit = circuit.assign_parameters({x: 0.001}, inplace=False)
bound_circuit.global_phase = 0.001

print(bound_circuit.parameters)
print(bound_circuit.global_phase)
