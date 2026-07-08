import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Create the base circuit first without specifying global_phase
base = QuantumCircuit(1)

# Now create the custom gate and add it to the base circuit separately
custom = base.to_gate().control(1)  # Example of adding control (if needed)
base.global_phase = x  # Set global phase after circuit creation

# Assign the parameters before creating the operator with the specified value
parameterized_gate = base.assign_parameters({x: math.pi})

# Create the operator from the parameterized gate
op = Operator(parameterized_gate)