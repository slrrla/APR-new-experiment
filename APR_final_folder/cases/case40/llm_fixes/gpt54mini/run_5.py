from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Qubits start in |0>; prepare second qubit in |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control qubit 0, target qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Display the circuit
display(qc.draw())

# Get the unitary
backend = Aer.get_backend('unitary_simulator')
tqc = transpile(qc, backend)
unitary = backend.run(tqc).result().get_unitary()

array_to_latex(unitary, pretext="\\text{Circuit = }")
