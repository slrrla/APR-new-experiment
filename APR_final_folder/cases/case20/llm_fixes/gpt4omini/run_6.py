import qiskit as qk
from qiskit import Aer

# Set up the backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create a quantum circuit and apply a Hadamard gate
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Create measurement circuits
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr[0], cr[0])
measure_Z.measure(qr[1], cr[1])

measure_X = qk.QuantumCircuit(qr, cr)
measure_X.measure(qr[0], cr[0])
measure_X.measure(qr[1], cr[1])

# Combine circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# Execute the circuits
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)

# Get results
result_1 = job_1.result()
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

# Print results
print("Counts for test_Z:", counts_Z)
print("Counts for test_X:", counts_X)