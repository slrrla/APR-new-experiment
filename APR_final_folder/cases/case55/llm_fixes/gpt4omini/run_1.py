from qiskit.opflow import EvolvedOp, X
from qiskit.quantum_info import Operator

# Create a coefficient for the X operator
coefficient = 0.5

# Wrap the X operator in a way that EvolvedOp can understand
op = EvolvedOp(coefficient * X)

# Convert it to an instruction
instruction = op.to_instruction()