import qiskit as qk
from qiskit_aer import Aer

# Backend
backend = Aer.get_backend("qasm_simulator")

# Circuit: prepare a simple state (example: |+0>)
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate into Z basis with H, then measure
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr[0])
measure_X.h(qr[1])
measure_X.measure(qr, cr)

# Compose full circuits
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run both circuits
job = backend.run([test_Z, test_X], shots=1000)
result = job.result()

# Get counts
counts_Z = result.get_counts(test_Z)
counts_X = result.get_counts(test_X)

print("Z-basis counts:", counts_Z)
print("X-basis counts:", counts_X)