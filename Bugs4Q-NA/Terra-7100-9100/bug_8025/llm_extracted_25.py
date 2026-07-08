from qiskit.opflow import EvolvedOp, I, X

# Define a Hamiltonian
hamiltonian = 0.5 * X

# Create the evolved operator
op = EvolvedOp(hamiltonian)
instruction = op.to_instruction()