import math
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Put the parameter into a phase gate rather than the circuit's global_phase
custom = QuantumCircuit(1)
custom.p(x, 0)            # parameterized phase operation on the qubit
custom_gate = custom.to_gate()

base = QuantumCircuit(1)
base.append(custom_gate, [0], [])

bound = base.assign_parameters({x: math.pi})
op = Operator(bound)
