from qiskit import *
from qiskit.visualization import plot_histogram

# Create a Quantum Circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply quantum gates
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)

# Measure the qubits after all operations
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])  # Measure all qubits in a single line

# Execute the circuit on a quantum simulator backend
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)
result = job.result()
count = result.get_counts()

# Visualize the results
plot_histogram(count)