import qiskit as qk
from qiskit_aer import AerSimulator

# Backend
my_backend = AerSimulator()

# Registers
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")

# Prepare state
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate basis with H before measuring
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)
measure_X.measure(qr, cr)

# Build full circuits
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run
job = my_backend.run([test_Z, test_X], shots=1000)
result = job.result()

print("Z-basis counts:", result.get_counts(test_Z))
print("X-basis counts:", result.get_counts(test_X))
