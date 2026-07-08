import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

custom_circ = QuantumCircuit(1)
custom_circ.global_phase = x
custom_bound = custom_circ.assign_parameters({x: math.pi}).to_gate()

base = QuantumCircuit(1)
base.append(custom_bound, [0])

op = Operator(base)
print(op)
