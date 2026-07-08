QuantumCircuit(1, global_phase=x).to_gate()
  

import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Put the parameterized global phase directly on the circuit
qc = QuantumCircuit(1, global_phase=x)

# Bind the parameter before converting to Operator
qc_bound = qc.assign_parameters({x: math.pi})

op = Operator(qc_bound)
print(op)


import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

template = QuantumCircuit(1, global_phase=x)
bound_gate = template.assign_parameters({x: math.pi}).to_gate()

base = QuantumCircuit(1)
base.append(bound_gate, [0])

op = Operator(base)
print(op)