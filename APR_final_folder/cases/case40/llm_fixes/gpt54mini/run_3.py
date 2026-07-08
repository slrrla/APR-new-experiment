from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import array_to_latex

# Create a 2-qubit circuit
qc = QuantumCircuit(2)

# Prepare |0> on qubit 0: no action needed
# Prepare |1> on qubit 1
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Display circuit
print(qc.draw())

# Get the unitary
backend = AerSimulator(method="unitary")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
unitary = result.get_unitary(tqc)

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
