
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Put the parameter into an instruction (e.g., RZ) so it is bindable
custom_circ = QuantumCircuit(1)
custom_circ.rz(x, 0)          # parameterized instruction
custom = custom_circ.to_gate()

base = QuantumCircuit(1)
base.append(custom, [0])

# Bind the parameter to a numeric value and convert to an Operator
bound = base.assign_parameters({x: math.pi})
op = Operator(bound)

# op now is a numeric Operator without unresolved parameters
