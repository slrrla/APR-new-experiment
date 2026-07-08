
import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# build the custom circuit with a symbolic global phase
custom_qc = QuantumCircuit(1, global_phase=x)

# assign the parameter to a numeric value before converting to a Gate
custom_qc = custom_qc.assign_parameters({x: math.pi})

# now convert to a Gate (gate has numeric global phase)
custom = custom_qc.to_gate()

# append to base circuit and build the Operator
base = QuantumCircuit(1)
base.append(custom, [0])
op = Operator(base)
