import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create the base quantum circuit
base = QuantumCircuit(1)

# Set the global phase after the circuit is created
base.global_phase = x

# Create the custom gate from the base circuit
custom = base.to_gate()

# Assign parameters to the Operator
operator = Operator(custom.assign_parameters({x: math.pi}))

print(operator)