from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Bind normal circuit parameters if needed
# circuit.assign_parameters({...}, inplace=True)

# Bind the global phase explicitly
circuit.global_phase = circuit.global_phase.assign(x, 0.001)

print(circuit.parameters)
print(circuit.global_phase)
