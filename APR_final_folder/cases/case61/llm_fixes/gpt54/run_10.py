QuantumCircuit(1, global_phase=x).to_gate()
  

  base.assign_parameters({x: math.pi})
  

import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Bind the parameter before converting the circuit to a gate
custom_circ = QuantumCircuit(1, global_phase=x)
bound_custom = custom_circ.assign_parameters({x: math.pi}).to_gate()

base = QuantumCircuit(1)
base.append(bound_custom, [0])

op = Operator(base)
print(op)