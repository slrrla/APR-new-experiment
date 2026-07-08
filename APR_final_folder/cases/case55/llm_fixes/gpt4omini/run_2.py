from qiskit.opflow import EvolvedOp, X, I
from qiskit.quantum_info import Statevector

# Define the time parameter
time = 0.5

# Construct the operator using a valid way
operator = time * X

# Create the evolved operator
op = EvolvedOp(operator)

# Convert to instruction
instruction = op.to_instruction()

# Optional: Print the instruction to verify
print(instruction)