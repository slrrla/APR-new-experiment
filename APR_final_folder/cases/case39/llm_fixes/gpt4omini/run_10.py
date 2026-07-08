from qiskit import *
from qiskit.visualization import plot_histogram

# Create a Quantum Circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply gates
qc.cx(3, 1)
qc.cx(1, 0)
qc.ccx(3, 2, 1)  # To ensure correct control for ccx
qc.cx(1, 2)
qc.cx(3, 2)

# Measure the qubits
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])  # Measure all qubits in an order that respects dependencies

# Execute the circuit on a qasm simulator
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)

# Get the results and plot the histogram
result = job.result()
count = result.get_counts()
plot_histogram(count)