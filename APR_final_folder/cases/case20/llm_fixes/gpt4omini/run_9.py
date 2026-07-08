import qiskit as qk
from qiskit import Aer

# Set up backend
my_backend = Aer.get_backend("qasm_simulator")

# Create quantum and classical registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Create a quantum circuit and apply Hadamard gate
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Create measurement for Z basis
qc.measure(qr[0], cr[0])
qc.measure(qr[1], cr[1])  # Add measurement for second qubit

# Execute the circuit
job_1 = qk.execute(qc, backend=my_backend, shots=1000)
result_1 = job_1.result()

# Get counts
counts = result_1.get_counts(qc)
print(counts)