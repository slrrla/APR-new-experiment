
from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Bind parameters in circuit operations (returns a new circuit object)
bound = circuit.assign_parameters({x: 0.001}, inplace=False)

# Ensure global_phase is also updated. ParameterExpression objects expose bind/assign
gp = bound.global_phase
if hasattr(gp, "bind"):
    bound.global_phase = gp.bind({x: 0.001})
elif hasattr(gp, "assign"):
    bound.global_phase = gp.assign({x: 0.001})
else:
    # fallback: set numeric value directly
    bound.global_phase = 0.001

print(bound.parameters)      # should be empty
print(bound.global_phase)    # should be 0.001
