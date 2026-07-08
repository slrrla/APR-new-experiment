from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")

circuit.global_phase = x

bound_circuit = circuit.assign_parameters({x: 0.001}, inplace=False)
bound_circuit.global_phase = 0.001

print(bound_circuit.parameters)
print(bound_circuit.global_phase)
