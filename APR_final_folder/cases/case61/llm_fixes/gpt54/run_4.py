import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

qc = QuantumCircuit(1, global_phase=x)
bound_gate = qc.assign_parameters({x: math.pi}).to_gate()

base = QuantumCircuit(1)
base.append(bound_gate, [0])

op = Operator(base)
print(op)
