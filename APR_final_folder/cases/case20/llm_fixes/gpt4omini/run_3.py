import qiskit as qk
from qiskit import Aer

# Set the backend
my_backend = Aer.get_backend("qasm_simulator")

# Create the quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create the quantum circuit and apply Hadamard gate
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Create measurement circuits
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

measure_X = qk.QuantumCircuit(qr, cr)
measure_X.measure(qr, cr)

# Combine the circuits into a full circuit
test_Z = qc + measure_Z
test_X = qc + measure_X

# Execute each circuit separately and retrieve results
job_1 = qk.execute(test_Z, backend=my_backend, shots=1000)
result_1_Z = job_1.result()
counts_Z = result_1_Z.get_counts(test_Z)

job_2 = qk.execute(test_X, backend=my_backend, shots=1000)
result_1_X = job_2.result()
counts_X = result_1_X.get_counts(test_X)

# Print results
print(f"Counts for test_Z: {counts_Z}")
print(f"Counts for test_X: {counts_X}")