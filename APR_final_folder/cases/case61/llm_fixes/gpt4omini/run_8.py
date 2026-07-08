import math
from qiskit.circuit import QuantumCircuit
from qiskit.quantum_info import Operator

# Define the fixed global phase
global_phase_value = math.pi

# Create a quantum circuit with the fixed global phase
base = QuantumCircuit(1)
base.global_phase = global_phase_value  # Set the global phase directly

# Create the operator using the updated circuit
custom_operator = Operator(base)

# The custom operator is now ready to be used
print(custom_operator)