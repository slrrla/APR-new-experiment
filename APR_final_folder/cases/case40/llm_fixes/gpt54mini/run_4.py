from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01>: first qubit stays |0>, second qubit set to |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control qubit 0, target qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Display circuit
print(qc.draw())

# Get the unitary of the circuit
unitary = Operator(qc).data
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
