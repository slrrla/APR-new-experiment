import math

from qiskit.circuit import QuantumCircuit
from qiskit.quantum_info import Operator

# Use a numeric global phase directly
custom = QuantumCircuit(1, global_phase=math.pi).to_gate()

base = QuantumCircuit(1)
base.append(custom, [0], [])

op = Operator(base)
print(op)


import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

custom_circuit = QuantumCircuit(1, global_phase=x)
custom_circuit = custom_circuit.assign_parameters({x: math.pi})
custom = custom_circuit.to_gate()

base = QuantumCircuit(1)
base.append(custom, [0], [])

op = Operator(base)
print(op)