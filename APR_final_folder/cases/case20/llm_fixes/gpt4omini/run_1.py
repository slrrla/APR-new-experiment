import qiskit as qk
from qiskit import Aer

# Set up backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create quantum circuit and apply Hadamard gate
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Measure in Z basis
qc.measure(qr, cr)

# Execute the circuit
job_1 = qk.execute(qc, backend=my_backend, shots=1000)

# Retrieve results
result_1 = job_1.result()
counts = result_1.get_counts(qc)
print(counts)