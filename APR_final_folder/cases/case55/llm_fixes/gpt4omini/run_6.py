from qiskit.opflow import EvolvedOp, X
from qiskit.quantum_info import Pauli

# Define the operator using a Pauli object
operator = 0.5 * Pauli('X')

# Create an EvolvedOp instance
op = EvolvedOp(operator)

# Convert to instruction
instruction = op.to_instruction()