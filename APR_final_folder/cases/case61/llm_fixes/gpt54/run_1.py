import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

custom_circuit = QuantumCircuit(1, global_phase=x)
bound_custom = custom_circuit.assign_parameters({x: math.pi})
custom_gate = bound_custom.to_gate()

base = QuantumCircuit(1)
base.append(custom_gate, [0], [])

op = Operator(base)
