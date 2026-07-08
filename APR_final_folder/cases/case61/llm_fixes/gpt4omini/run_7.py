import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create a base circuit
base = QuantumCircuit(1)

# Create a gate with a parameter and set the global phase properly
custom_gate = QuantumCircuit(1)
custom_gate.global_phase = x
custom_gate.h(0)  # Example operation; you can replace with any other gates

# Convert to gate
custom = custom_gate.to_gate()

# Append the custom gate to the base circuit
base.append(custom, [0])

# Assign parameters and create operator
op = Operator(base.assign_parameters({x: math.pi}))