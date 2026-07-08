from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01>:
# qubit 0 -> |0> (default)
# qubit 1 -> |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control qubit 0, target qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Draw circuit if desired
# print(qc.draw())

# Compute the unitary
backend = Aer.get_backend("unitary_simulator")
unitary = backend.run(qc).result().get_unitary(qc)

array_to_latex(unitary, pretext=r"\text{Circuit = }\n")