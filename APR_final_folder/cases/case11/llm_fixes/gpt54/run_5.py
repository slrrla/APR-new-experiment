from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

bound = circuit.assign_parameters({}, inplace=False)
bound.global_phase = 0.001

print(bound.parameters)
print(bound.global_phase)
