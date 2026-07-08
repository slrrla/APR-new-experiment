from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import array_to_latex

# Create a 2-qubit quantum circuit
qc = QuantumCircuit(2)

# Qubit 0 is already in |0>
# Prepare qubit 1 in |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Draw the circuit if desired
# print(qc.draw())

# Compute the unitary
backend = Aer.get_backend("unitary_simulator")
result = backend.run(qc).result()
unitary = result.get_unitary(qc)

array_to_latex(unitary, pretext="\\text{Circuit = }\n")