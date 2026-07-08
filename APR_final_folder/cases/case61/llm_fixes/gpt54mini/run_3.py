import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

custom = QuantumCircuit(1, global_phase=x)
custom = custom.assign_parameters({x: math.pi}).to_gate()

base = QuantumCircuit(1)
base.append(custom, [0], [])

op = Operator(base)
print(op)
