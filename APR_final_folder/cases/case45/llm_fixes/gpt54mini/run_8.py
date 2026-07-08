from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# Create a 1-qubit circuit
qc = QuantumCircuit(1)

# Get the statevector directly from the circuit
state = Statevector.from_instruction(qc)

print(state)