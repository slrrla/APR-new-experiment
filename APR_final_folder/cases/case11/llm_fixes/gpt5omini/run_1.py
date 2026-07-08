
from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# assign parameters for the circuit (this will NOT change global_phase)
circuit.assign_parameters({x: 0.001}, inplace=True)

# explicitly bind/replace the parameter in global_phase
try:
    # If ParameterExpression.bind is available it will evaluate the expression
    circuit.global_phase = circuit.global_phase.bind({x: 0.001})
except Exception:
    # Fallback: set numeric value directly
    circuit.global_phase = 0.001

print(circuit.parameters)      # should be empty if all parameters were bound
print(circuit.global_phase)    # 0.001
