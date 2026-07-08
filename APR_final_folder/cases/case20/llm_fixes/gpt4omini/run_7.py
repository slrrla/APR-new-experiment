import qiskit as qk
from qiskit import Aer

# Set up the backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create a quantum circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])  # Apply Hadamard gate

# Create measurement circuits
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)  # Measure in Z basis

measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)  # Apply Hadamard before measurement for X basis
measure_X.measure(qr, cr)  # Measure in X basis

# Create a list of circuits for execution
circuits = [qc + measure_Z, qc + measure_X]

# Execute the circuits
job_1 = qk.execute(circuits, backend=my_backend, shots=1000)

# Get results
result_1 = job_1.result()
counts_Z = result_1.get_counts(circuits[0])  # For Z basis measurement
counts_X = result_1.get_counts(circuits[1])  # For X basis measurement

print("Counts for Z basis:", counts_Z)
print("Counts for X basis:", counts_X)