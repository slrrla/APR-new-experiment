
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# create a gate whose definition uses a parameter-valued global_phase
custom = QuantumCircuit(1, global_phase=x).to_gate()

base = QuantumCircuit(1)
base.append(custom, [0], [])

# bind parameter(s)
bound = base.assign_parameters({x: math.pi})

# assign a numeric global_phase on the bound circuit (must be a float)
# (assign_parameters does not replace Parameter values that were stored in global_phase)
bound.global_phase = float(math.pi)

op = Operator(bound)  # now succeeds because global_phase is numeric
# op can be used further
