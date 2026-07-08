from qiskit import QuantumCircuit, execute, Aer
from qiskit.visualization import plot_histogram

qc = QuantumCircuit(4, 4)

# Prepare the initial state more clearly
qc.x(3)  # Set qubit 3 to |1> as an example to ensure ccx has the right control input

# Apply the gates
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)  # Ensure qubit 3 is in the correct state for this operation
qc.cx(1, 2)
qc.cx(3, 2)

# Measure after all operations
qc.measure([0, 1, 2, 3], [0, 1, 2, 3])  # Measure all qubits

# Execute the circuit
job = execute(qc, backend=Aer.get_backend('qasm_simulator'), shots=1024)
result = job.result()
count = result.get_counts()
plot_histogram(count)