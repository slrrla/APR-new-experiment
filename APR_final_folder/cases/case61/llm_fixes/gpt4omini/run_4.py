import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create a base circuit
base = QuantumCircuit(1)
# Set the global phase after creating the circuit
base.global_phase = x

# Convert the circuit to a gate
custom = base.to_gate()

# Assign the parameter value and create the operator
operator = Operator(custom.assign_parameters({x: math.pi}))