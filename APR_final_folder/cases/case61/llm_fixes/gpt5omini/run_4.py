
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create a small parameterized circuit that uses the Parameter as a gate rotation/phase
custom = QuantumCircuit(1)
custom.p(x, 0)            # use phase gate parameterized by x (could also use rz(x,0))
custom_gate = custom.to_gate()

# Append the parameterized gate to a circuit that will be converted to an Operator
base = QuantumCircuit(1)
base.append(custom_gate, [0])

# Bind/assign the parameter to a numeric value, then construct the Operator
# Depending on your Qiskit version you may use assign_parameters or bind_parameters:
try:
    bound = base.assign_parameters({x: math.pi})
except AttributeError:
    bound = base.bind_parameters({x: math.pi})

op = Operator(bound)
print(op)
