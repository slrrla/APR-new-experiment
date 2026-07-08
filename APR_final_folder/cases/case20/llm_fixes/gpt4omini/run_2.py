import qiskit as qk
from qiskit import Aer

# Get the backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create the main quantum circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])  # Apply Hadamard gate to first qubit

# Create measurement circuit for Z-basis
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# Create measurement circuit for X-basis
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)  # Apply Hadamard gates to measure in X-basis
measure_X.measure(qr, cr)

# Combine the circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# Execute the circuits on the backend
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)

# Get the results
result_1 = job_1.result()

# Get counts for each circuit
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Counts for Z-basis measurement:", counts_Z)
print("Counts for X-basis measurement:", counts_X)