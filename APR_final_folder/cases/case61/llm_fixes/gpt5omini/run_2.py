
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# create the parametrized circuit, bind its parameter first, then convert to a Gate
param_circ = QuantumCircuit(1, global_phase=x)
bound_circ = param_circ.assign_parameters({x: math.pi})
custom_gate = bound_circ.to_gate()

base = QuantumCircuit(1)
base.append(custom_gate, [0], [])

# Now Operator() works because there are no remaining symbolic Parameters in global_phase
op = Operator(base)
print(op)
