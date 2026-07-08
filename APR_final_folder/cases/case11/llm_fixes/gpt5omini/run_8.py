from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# replace parameter values in the circuit, then set global_phase explicitly
circuit.assign_parameters({x: 0.001}, inplace=True)
circuit.global_phase = 0.001

print(circuit.parameters)    # should not contain x any more
print(circuit.global_phase)  # 0.001
