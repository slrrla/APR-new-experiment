
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")

# assign a parameter to the global phase (this by itself will not be substituted)
circuit.global_phase = x

# assign parameters for the circuit (this will not change global_phase automatically)
circuit.assign_parameters({x: 0.001}, inplace=True)

# Manually replace any leftover Parameter in global_phase using the same mapping
mapping = {x: 0.001}
gp = circuit.global_phase
# If gp is exactly one of the Parameter keys, replace with numeric value
if gp in mapping:
    circuit.global_phase = mapping[gp]
# If gp is a ParameterExpression that combines parameters, evaluate it where possible.
# (Many practical cases are a single Parameter; for more complex expressions you should
# evaluate the expression using the mapping to produce a float.)

print(circuit.parameters)     # parameters used in gates (x will be gone if used in gates)
print(circuit.global_phase)   # will now be 0.001
