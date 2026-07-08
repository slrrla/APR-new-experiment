from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import array_to_latex
from qiskit import transpile

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Qubits start in |00>, so to prepare |01>, flip qubit 1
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
compiled = transpile(qc, backend)
result = backend.run(compiled).result()
unitary = result.get_unitary()

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
