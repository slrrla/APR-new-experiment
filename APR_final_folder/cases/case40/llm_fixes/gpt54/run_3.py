from qiskit import QuantumCircuit
from qiskit.visualization import array_to_latex
from qiskit.quantum_info import Operator

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initial state is |00> by default; set second qubit to |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control=0, target=1
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Get the unitary of the circuit
unitary = Operator(qc).data

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
