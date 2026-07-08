from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initial state is already |00>
# Set first qubit to |0> and second qubit to |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control=0, target=1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Compute the unitary directly
unitary = Operator(qc).data

# Display as LaTeX
array_to_latex(unitary, pretext="\\text{Circuit = }\n")


    from qiskit_aer import Aer