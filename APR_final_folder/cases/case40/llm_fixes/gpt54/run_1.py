from qiskit import QuantumCircuit, transpile
from qiskit.visualization import array_to_latex
from qiskit_aer import Aer

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initial state is already |00>
# To prepare |01>, flip qubit 1
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control qubit 0, target qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Get the unitary
usim = Aer.get_backend("unitary_simulator")
tqc = transpile(qc, usim)
result = usim.run(tqc).result()
unitary = result.get_unitary(tqc)

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
