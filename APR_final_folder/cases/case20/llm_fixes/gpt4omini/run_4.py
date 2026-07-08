import qiskit as qk
from qiskit import Aer

# Define the backend
my_backend = Aer.get_backend("qasm_simulator")

# Define quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create a quantum circuit and apply a Hadamard gate
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Create measurement circuits
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)  # Measure the quantum register into the classical register

measure_X = qk.QuantumCircuit(qr, cr)
measure_X.measure(qr, cr)  # Measure the quantum register into the classical register

# Execute each circuit individually
job_1_Z = qk.execute(qc + measure_Z, backend=my_backend, shots=1000)
job_1_X = qk.execute(qc + measure_X, backend=my_backend, shots=1000)

# Get results for each job
result_1_Z = job_1_Z.result()
result_1_X = job_1_X.result()

# Retrieve counts for each measurement
counts_Z = result_1_Z.get_counts()
counts_X = result_1_X.get_counts()

print("Counts for Z measurement:", counts_Z)
print("Counts for X measurement:", counts_X)