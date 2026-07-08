
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.visualization import array_to_latex

# create a 2-qubit circuit
qc = QuantumCircuit(2)

# Correctly set qubit 0 to |0> and qubit 1 to |1>
# Option A: initialize with explicit 1-qubit statevectors
qc.initialize([1, 0], 0)   # |0> on qubit 0 (redundant but explicit)
qc.initialize([0, 1], 1)   # |1> on qubit 1

# Option B (equivalently): reset and flip qubit 1
# qc.reset(0)
# qc.reset(1)
# qc.x(1)

# Apply Hadamards to both qubits
qc.h([0, 1])

# CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Apply Hadamards again to both qubits
qc.h([0, 1])

# Get the unitary of the whole circuit (stable across Qiskit versions)
unitary = Operator(qc).data

# Display as LaTeX if desired
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
