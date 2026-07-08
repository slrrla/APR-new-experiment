from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")

# Set the parameterized global phase
circuit.global_phase = x

# Bind circuit parameters
bound_circuit = circuit.assign_parameters({x: 0.001}, inplace=False)

# Explicitly ensure the global phase is numeric
bound_circuit.global_phase = float(bound_circuit.global_phase)

print(bound_circuit.parameters)
print(bound_circuit.global_phase)


  circuit.global_phase = 0.001