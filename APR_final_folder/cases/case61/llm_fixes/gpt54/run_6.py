import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create the parameterized circuit
custom_circ = QuantumCircuit(1, global_phase=x)

# Bind the parameter before converting to a gate
bound_custom_gate = custom_circ.assign_parameters({x: math.pi}).to_gate()

base = QuantumCircuit(1)
base.append(bound_custom_gate, [0])

op = Operator(base)
print(op)


import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

base = QuantumCircuit(1, global_phase=x)
bound_base = base.assign_parameters({x: math.pi})

op = Operator(bound_base)
print(op)