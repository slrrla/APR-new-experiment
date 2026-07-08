from qiskit import *
from qiskit.visualization import plot_histogram

# Create a quantum circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Apply a series of gates
qc.cx(3, 1)  # CNOT from qubit 3 to qubit 1
qc.cx(1, 0)  # CNOT from qubit 1 to qubit 0
# The Toffoli gate is applied after ensuring qubits are in the correct state
qc.ccx(1, 3, 2)  # Toffoli gate: control on qubit 1 and 3, target on qubit 2
qc.cx(3, 2)      # CNOT from qubit 3 to qubit 2
qc.cx(1, 2)      # CNOT from qubit 1 to qubit 2

# Measure the qubits
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)

# Execute the circuit on a quantum simulator
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)
result = job.result()

# Get counts and plot histogram
count = result.get_counts()
plot_histogram(count)