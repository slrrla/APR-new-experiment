
import math
from qiskit.circuit import Parameter
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Define the gate circuit with a parameter
custom_def = QuantumCircuit(1, global_phase=x)

# Bind the parameter before creating a Gate
bound_custom_def = custom_def.assign_parameters({x: math.pi})

# Now convert to a Gate (it will be parameter-free)
custom_gate = bound_custom_def.to_gate()

# Use the gate in another circuit and form its Operator
base = QuantumCircuit(1)
base.append(custom_gate, [0])

op = Operator(base)  # now succeeds because no parameters remain
