from qiskit import *
from qiskit.visualization import plot_histogram

# Creating a quantum circuit with 4 qubits and 4 classical bits
qc = QuantumCircuit(4, 4)

# Applying gates in a corrected order
qc.cx(3, 1)  # CNOT from qubit 3 to qubit 1
qc.cx(1, 0)  # CNOT from qubit 1 to qubit 0
qc.ccx(3, 2, 1)  # Toffoli gate with control qubits 3 and 2, target qubit 1
qc.cx(1, 2)  # CNOT from qubit 1 to qubit 2
qc.cx(3, 2)  # CNOT from qubit 3 to qubit 2

# Measuring the qubits
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)

# Executing the circuit on a quantum simulator
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)
result = job.result()
count = result.get_counts()

# Plotting the histogram of results
plot_histogram(count)