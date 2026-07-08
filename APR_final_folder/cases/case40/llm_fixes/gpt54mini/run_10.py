from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.compiler import assemble
from qiskit.visualization import array_to_latex

# Create a 2-qubit quantum circuit
qc = QuantumCircuit(2)

# Prepare |01>:
# qubit 0 -> |0>, qubit 1 -> |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Optional: visualize circuit
print(qc.draw())

# Simulate the unitary
backend = Aer.get_backend("unitary_simulator")
qobj = assemble(qc)
unitary = backend.run(qobj).result().get_unitary()

# Display as LaTeX
array_to_latex(unitary, pretext="\\text{Circuit = }\n")