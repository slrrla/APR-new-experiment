
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create a gate whose global_phase is parameterized
custom = QuantumCircuit(1, global_phase=x).to_gate()

# Bind the parameter on the gate itself before appending
custom_bound = custom.assign_parameters({x: math.pi})

base = QuantumCircuit(1)
base.append(custom_bound, [0])

# Now Operator succeeds because there are no remaining Parameters
op = Operator(base)
