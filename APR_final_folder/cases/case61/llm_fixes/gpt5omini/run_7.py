
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Do not put a Parameter into global_phase; use a parameterized gate instead.
custom = QuantumCircuit(1)
custom.p(x, 0)           # parameterized phase on the qubit
gate = custom.to_gate()

base = QuantumCircuit(1)
base.append(gate, [0], [])

# Now assign the parameter and obtain a numeric Operator
op = Operator(base.assign_parameters({x: math.pi}))
