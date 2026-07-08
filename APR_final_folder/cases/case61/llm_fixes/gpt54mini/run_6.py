import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Keep the parameterized circuit explicit
custom_circuit = QuantumCircuit(1, global_phase=x)
custom_gate = custom_circuit.to_gate()

base = QuantumCircuit(1)
base.append(custom_gate, [0], [])

# Bind the parameter before constructing the Operator
bound_base = base.assign_parameters({x: math.pi})

op = Operator(bound_base)
print(op)