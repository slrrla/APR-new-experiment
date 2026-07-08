from qiskit.opflow import EvolvedOp, X, I
from qiskit.circuit import QuantumCircuit

# Define the evolution time and operator
time = 0.5
operator = time * X

# Create a quantum circuit for the operator
qc = QuantumCircuit(1)
qc.append(operator.to_instruction(), [0])

# Now we can convert it to an EvolvedOp
op = EvolvedOp(operator)
instruction = op.to_instruction()