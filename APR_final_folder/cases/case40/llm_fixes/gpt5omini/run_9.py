
from qiskit import QuantumCircuit, Aer, transpile, assemble
from qiskit.visualization import array_to_latex

qc = QuantumCircuit(2)
# first qubit is |0> by default
# set second qubit to |1>
qc.x(1)

# Apply Hadamard to both qubits
qc.h([0, 1])

# CNOT (control=0, target=1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h([0, 1])

# simulate and get unitary
backend = Aer.get_backend('unitary_simulator')
tqc = transpile(qc, backend)
qobj = assemble(tqc)
unitary = backend.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")
