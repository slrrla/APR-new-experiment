import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

# Define a parameter
x = Parameter("x")

# Create a base quantum circuit with a single qubit
base = QuantumCircuit(1)

# Add a phase shift gate with the parameter x
base.rz(x, 0)

# Assign the parameter and convert to a unitary operator
unitary_operator = Operator(base.bind_parameters({x: math.pi}))

# Output the operator
print(unitary_operator)