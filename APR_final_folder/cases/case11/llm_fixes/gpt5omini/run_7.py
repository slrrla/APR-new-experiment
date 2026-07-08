
from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# assign parameters used in gates
circuit.assign_parameters({x: 0.001}, inplace=True)

# assign the global_phase explicitly because assign_parameters does not update that attribute
try:
    # If global_phase is a ParameterExpression, bind/substitute the parameter
    circuit.global_phase = circuit.global_phase.bind({x: 0.001})
except Exception:
    # Fallback: set numeric value directly
    circuit.global_phase = 0.001

print(circuit.parameters)      # now should be empty set
print(circuit.global_phase)    # numeric 0.001
