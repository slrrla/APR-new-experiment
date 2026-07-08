from qiskit.opflow import EvolvedOp, X, CircuitOp

# Wrap X operator in CircuitOp
op = EvolvedOp(0.5 * CircuitOp(X))
instruction = op.to_instruction()