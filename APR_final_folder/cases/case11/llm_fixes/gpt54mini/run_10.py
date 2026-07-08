from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)

x = Parameter("x")

# Use a symbolic phase expression only if your Qiskit version supports it,
# but bind it explicitly via assign_parameters on the phase expression.
circuit.global_phase = x

bound_circuit = circuit.assign_parameters({x: 0.001}, inplace=False)

print(bound_circuit.parameters)
print(bound_circuit.global_phase)


from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
circuit.global_phase = 0.001

print(circuit.parameters)
print(circuit.global_phase)