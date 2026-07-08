from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# assign numeric value for the global phase explicitly (assign_parameters won't touch global_phase)
circuit.global_phase = 0.001

print(circuit.parameters)     # will show parameters used by gates (not global_phase)
print(circuit.global_phase)   # now a numeric value 0.001
