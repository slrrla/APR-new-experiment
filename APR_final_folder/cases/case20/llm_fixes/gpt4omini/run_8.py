import qiskit as qk
from qiskit import Aer

# Set up the backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create the main quantum circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])  # Apply Hadamard gate
qc.measure(qr, cr)  # Measure in standard basis

# Create measurement circuits
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)  # Prepare for X basis measurement
measure_X.measure(qr, cr)

# Execute the circuits separately
job_1 = qk.execute(qc, backend=my_backend, shots=1000)
result_1 = job_1.result()
counts_Z = result_1.get_counts(qc)

job_2 = qk.execute(measure_X, backend=my_backend, shots=1000)
result_2 = job_2.result()
counts_X = result_2.get_counts(measure_X)

print("Counts for Z measurement:", counts_Z)
print("Counts for X measurement:", counts_X)