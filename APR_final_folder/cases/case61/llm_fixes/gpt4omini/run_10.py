import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create a base circuit
base = QuantumCircuit(1)

# Apply the global phase after creating the circuit
base.global_phase = x

# Define a custom gate as a circuit with a parameter
custom = base.to_gate()

# Assign parameter value
param_value = {x: math.pi}

# Create an Operator from the circuit with assigned parameters
operator = Operator(base.bind_parameters(param_value))

print(operator)