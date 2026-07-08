import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

# Define the parameter
x = Parameter("x")

# Create a base circuit
base = QuantumCircuit(1)

# Create a custom gate with a parameterized rotation
base.ry(x, 0)  # Using ry gate, as it can incorporate the parameter

# Create the operator with a specific parameter value
custom_operator = Operator(base.assign_parameters({x: math.pi}))

# Now custom_operator can be used as needed