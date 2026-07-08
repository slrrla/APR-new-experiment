from qiskit.opflow import EvolvedOp, X, I, Statevector

# Define the operator using Qiskit's operator algebra
operator = 0.5 * (X ^ I)  # Create a 2-qubit operator with X on the first qubit

# Evolve the operator
op = EvolvedOp(operator)
instruction = op.to_instruction()