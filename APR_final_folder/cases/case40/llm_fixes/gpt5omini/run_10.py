
from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a 2-qubit circuit
qc = QuantumCircuit(2)

# Set first qubit to |0> and second qubit to |1>
qc.initialize([1, 0], 0)   # |0> on qubit 0
qc.initialize([0, 1], 1)   # |1> on qubit 1

# Apply Hadamard to both qubits, CNOT, then Hadamard to both again
qc.h([0, 1])
qc.cx(0, 1)
qc.h([0, 1])

# Get the unitary
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = backend.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
