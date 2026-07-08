import qiskit as qk
from qiskit import Aer

# Set up the backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create the main quantum circuit
qc = qk.QuantumCircuit(qr, cr)

# Apply Hadamard gate
qc.h(qr[0])

# Measure in the Z basis
qc.measure(qr, cr)

# Create another circuit for measuring in the X basis
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)  # Apply Hadamard to change basis to X
measure_X.measure(qr, cr)

# Combine circuits
test_Z = qc  # No additional circuit needed for Z measurements
test_X = measure_X  # Use the measure_X circuit for X measurements

# Execute the circuits
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# Get counts for both measurements
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Counts for Z measurement:", counts_Z)
print("Counts for X measurement:", counts_X)