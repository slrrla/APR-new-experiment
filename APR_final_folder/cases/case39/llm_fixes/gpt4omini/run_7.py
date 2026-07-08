from qiskit import *
from qiskit.visualization import plot_histogram

# Create a quantum circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply quantum gates
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)

# Measure all qubits
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

# Execute the circuit on a qasm simulator backend
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)

# Get results and plot histogram
result = job.result()
count = result.get_counts()
plot_histogram(count)