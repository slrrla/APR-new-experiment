from qiskit import QuantumCircuit, transpile, Aer
from qiskit.visualization import array_to_latex

# create 2-qubit circuit (starts in |00> by default)
qc = QuantumCircuit(2)

# set second qubit to |1> (qubit index 1)
qc.x(1)

# Apply Hadamard to both qubits
qc.h([0, 1])

# Apply CNOT (control=0, target=1)
qc.cx(0, 1)

# Apply Hadamard to both qubits
qc.h([0, 1])

# simulate to get unitary
backend = Aer.get_backend('unitary_simulator')
tcirc = transpile(qc, backend)
job = backend.run(tcirc)
result = job.result()

# get_unitary may accept the transpiled circuit or none depending on version
try:
    unitary = result.get_unitary(tcirc)
except TypeError:
    unitary = result.get_unitary()

array_to_latex(unitary, pretext="\\text{Circuit = }\n")
