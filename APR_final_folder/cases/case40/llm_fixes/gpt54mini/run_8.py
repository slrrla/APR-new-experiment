from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01>: first qubit = |0>, second qubit = |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT: control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Display circuit
print(qc.draw())

# Compute unitary
usim = Aer.get_backend('unitary_simulator')
unitary = usim.run(qc).result().get_unitary()

# Display unitary as LaTeX
array_to_latex(unitary, pretext="\\text{Circuit = }\n")