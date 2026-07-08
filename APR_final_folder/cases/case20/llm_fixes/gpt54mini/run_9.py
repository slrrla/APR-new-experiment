import qiskit as qk
from qiskit_aer import Aer

# Backend
my_backend = Aer.get_backend("qasm_simulator")

# Base state preparation circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])  # prepare a superposition on qubit 0

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate basis with H, then measure
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)
measure_X.measure(qr, cr)

# Compose state preparation with measurement circuits
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run both circuits
job_1 = my_backend.run([test_Z, test_X], shots=1000)
result_1 = job_1.result()

# Print counts
print("Z-basis counts:", result_1.get_counts(test_Z))
print("X-basis counts:", result_1.get_counts(test_X))