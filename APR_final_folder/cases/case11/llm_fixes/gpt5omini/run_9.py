
from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# bind parameters in the circuit (affects gates)
circuit.assign_parameters({x: 0.001}, inplace=True)

# assign the global phase explicitly because assign_parameters does not handle it
circuit.global_phase = 0.001

print(circuit.parameters)      # should reflect remaining free params (if any)
print(circuit.global_phase)    # now 0.001
