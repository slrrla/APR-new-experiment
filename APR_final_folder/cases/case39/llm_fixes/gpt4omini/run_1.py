from qiskit import *
from qiskit.visualization import plot_histogram

# Create a quantum circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply CNOT gates
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)

# Apply Toffoli gate properly
qc.ccx(3, 2, 1)  # Ensure qubit 1 is not both a control and target at the same time

# Continue with CNOT gates
qc.cx(1, 2)
qc.cx(3, 2)

# Measure all qubits
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)

# Execute the circuit on a quantum simulator
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)
result = job.result()
count = result.get_counts()

# Plot the results
plot_histogram(count)