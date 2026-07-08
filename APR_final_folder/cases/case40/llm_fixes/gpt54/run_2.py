from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.compiler import transpile
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initial state is |00> by default; set second qubit to |1>
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT: control qubit 0, target qubit 1
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

usim = Aer.get_backend('unitary_simulator')
tqc = transpile(qc, usim)
unitary = usim.run(tqc).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
