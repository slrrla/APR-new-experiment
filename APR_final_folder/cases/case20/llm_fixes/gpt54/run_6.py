import qiskit as qk
from qiskit_aer import Aer

# Backend
my_backend = Aer.get_backend("qasm_simulator")

# Registers and state-preparation circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)          # rotate X basis to Z basis before measuring
measure_X.measure(qr, cr)

# Combine preparation + measurement
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run both circuits
job = my_backend.run([test_Z, test_X], shots=1000)
result = job.result()

# Retrieve counts
counts_Z = result.get_counts(test_Z)
counts_X = result.get_counts(test_X)

print("Z-basis counts:", counts_Z)
print("X-basis counts:", counts_X)

# Optional: inspect circuits
print("\nCircuit measured in Z basis:")
print(test_Z.draw())

print("\nCircuit measured in X basis:")
print(test_X.draw())


from qiskit import transpile
circuits = transpile([test_Z, test_X], my_backend)
job = my_backend.run(circuits, shots=1000)