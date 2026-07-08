
from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)

# Use numeric global phase (do not make it a Parameter that you expect assign_parameters to handle)
circuit.global_phase = 0.001

print(circuit.parameters)     # will not include a Parameter for the global phase
print(circuit.global_phase)   # 0.001
