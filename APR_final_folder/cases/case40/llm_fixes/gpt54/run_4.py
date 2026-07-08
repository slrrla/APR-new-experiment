from qiskit import QuantumCircuit
from qiskit.visualization import array_to_latex
from qiskit_aer import Aer

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initial state is |00> by default
# Prepare |01> by flipping qubit 1
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control qubit 0, target qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Get unitary
backend = Aer.get_backend('unitary_simulator')
result = backend.run(qc).result()
unitary = result.get_unitary(qc)

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
