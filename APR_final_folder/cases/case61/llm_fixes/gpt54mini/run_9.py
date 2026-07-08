import math

from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.quantum_info import Operator

x = Parameter("x")

# Build the circuit with symbolic global phase
custom_circuit = QuantumCircuit(1, global_phase=x)

# Bind parameters before converting to a gate
custom_gate = custom_circuit.assign_parameters({x: math.pi}).to_gate()

base = QuantumCircuit(1)
base.append(custom_gate, [0], [])

op = Operator(base)
print(op)