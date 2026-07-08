circuit.global_phase = x


x = Parameter("x")
circuit.global_phase = x
circuit.assign_parameters({x: 0.001}, inplace=True)


from qiskit.circuit.library import EfficientSU2

# Create the circuit
circuit = EfficientSU2(1)

# Set a numeric global phase directly
circuit.global_phase = 0.001

print(circuit.parameters)     # Parameters from EfficientSU2 only
print(circuit.global_phase)   # 0.001


from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")

# Keep symbolic separately
phase_expr = x

# Bind externally, then assign numeric result to global_phase
bound_value = phase_expr.bind({x: 0.001})
circuit.global_phase = float(bound_value)

print(circuit.parameters)
print(circuit.global_phase)