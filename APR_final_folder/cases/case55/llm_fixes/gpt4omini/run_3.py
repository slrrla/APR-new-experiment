from qiskit.opflow import EvolvedOp, X
from qiskit.quantum_info import Operator

# Create an evolved operator with the correct format
op = EvolvedOp(X, 0.5)
instruction = op.to_instruction()

print(instruction)