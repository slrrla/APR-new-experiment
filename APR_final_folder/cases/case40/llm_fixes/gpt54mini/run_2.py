from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.quantum_info import Operator
from qiskit.visualization import array_to_latex

# Create a 2-qubit circuit
qc = QuantumCircuit(2)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Show circuit
print(qc.draw())

# Get unitary
backend = Aer.get_backend('unitary_simulator')
tqc = transpile(qc, backend)
unitary = backend.run(tqc).result().get_unitary()

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
