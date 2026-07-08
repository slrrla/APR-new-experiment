
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# create the parametrized circuit, then bind x before creating a Gate
custom_circ = QuantumCircuit(1, global_phase=x)
custom_bound = custom_circ.assign_parameters({x: math.pi})
custom = custom_bound.to_gate()

base = QuantumCircuit(1)
base.append(custom, [0], [])

op = Operator(base)  # now works because no unbound parameters remain
print(op)
