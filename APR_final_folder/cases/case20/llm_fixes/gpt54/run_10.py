import qiskit as qk
from qiskit_aer import Aer

# Backend
backend = Aer.get_backend("qasm_simulator")

# Base state-preparation circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)

qc.h(qr[0])  # prepare |+0>

# Z-basis measurement circuit
test_Z = qc.copy()
test_Z.measure(qr, cr)

# X-basis measurement circuit
test_X = qc.copy()
test_X.h(qr[0])      # rotate X basis to Z basis before measurement
test_X.measure(qr, cr)

# Run both circuits
job = backend.run([test_Z, test_X], shots=1000)
result = job.result()

# Print circuits and counts
print("Z-basis circuit:")
print(test_Z)
print("Z-basis counts:", result.get_counts(test_Z))

print("\nX-basis circuit:")
print(test_X)
print("X-basis counts:", result.get_counts(test_X))