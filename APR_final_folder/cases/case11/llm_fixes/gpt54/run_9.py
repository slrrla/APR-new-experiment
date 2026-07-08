circuit.global_phase = x
circuit.assign_parameters({x: 0.001}, inplace=True)


from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

# Build the circuit
circuit = EfficientSU2(1)

# If you want a symbolic phase, define it
x = Parameter("x")
circuit.global_phase = x

# Bind parameters into a new circuit, then explicitly set the numeric global phase
bound_circuit = circuit.assign_parameters({}, inplace=False)
bound_circuit.global_phase = 0.001

print(bound_circuit.parameters)
print(bound_circuit.global_phase)


from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
circuit.global_phase = 0.001

print(circuit.parameters)
print(circuit.global_phase)