from qiskit.opflow import EvolvedOp, X
from qiskit.quantum_info import Operator

# Create the operator using the Operator class to ensure it's of the right type
operator = Operator(X) * 0.5  # Using the Operator class to scale the X operator

op = EvolvedOp(operator)
inst = op.to_instruction()