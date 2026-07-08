import qiskit as qk
from qiskit import Aer

# Get the backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create a quantum circuit and apply Hadamard gate
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Create measurement circuits
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

measure_X = qk.QuantumCircuit(qr, cr)
measure_X.measure(qr, cr)

# Combine the circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# Execute the circuits
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)

# Get the results
result_1 = job_1.result()
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Counts for Z measurement:", counts_Z)
print("Counts for X measurement:", counts_X)