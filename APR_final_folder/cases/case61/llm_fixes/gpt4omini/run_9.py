import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

# Define the parameter
x = Parameter("x")

# Create a quantum circuit
base = QuantumCircuit(1)
# Apply a rotation gate with the parameter
base.rx(x, 0)

# Assign the parameter value
base = base.bind_parameters({x: math.pi})

# Convert to an operator
operator = Operator(base)

print(operator)