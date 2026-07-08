from qiskit import *
from qiskit.visualization import plot_histogram

# Create Quantum Circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply the quantum gates in the correct order
qc.cx(3, 2)  # Control qubit 3 to target qubit 2
qc.ccx(3, 1, 2)  # Controlled-Controlled X gate
qc.cx(1, 0)  # Control qubit 1 to target qubit 0
qc.cx(0, 1)  # Control qubit 0 to target qubit 1

# Measure all qubits
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

# Execute the circuit on the QASM simulator
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)
result = job.result()

# Retrieve and plot the counts
counts = result.get_counts()
plot_histogram(counts)