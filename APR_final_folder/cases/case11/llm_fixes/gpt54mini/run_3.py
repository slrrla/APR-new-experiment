from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

x = Parameter("x")
circuit = EfficientSU2(1)
circuit.global_phase = 0.001  # bind numerically rather than symbolically

print(circuit.parameters)
print(circuit.global_phase)
