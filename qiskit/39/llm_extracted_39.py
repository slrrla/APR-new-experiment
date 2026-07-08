from qiskit import *
from qiskit.visualization import plot_histogram

# Create Quantum Circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply CNOT gates
qc.cx(3, 2)  # CNOT from qubit 3 to qubit 2
qc.cx(2, 1)  # CNOT from qubit 2 to qubit 1
qc.cx(1, 0)  # CNOT from qubit 1 to qubit 0
qc.ccx(3, 2, 1)  # To ensure the correct control on qubit 1

# Measure the qubits
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])  # Measure all qubits to corresponding classical bits

# Execute the circuit using the QASM simulator
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)
result = job.result()
count = result.get_counts()

# Plot the histogram of results
plot_histogram(count)
