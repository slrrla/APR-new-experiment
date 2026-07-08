import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create a base circuit and apply the global phase as an operation
base = QuantumCircuit(1)
base.global_phase = x  # Set the global phase

# Create the custom gate and append it to the base circuit
custom = base.to_gate()
base.append(custom, [0])

# Assign the parameter and create the operator
operator = Operator(base.assign_parameters({x: math.pi}))