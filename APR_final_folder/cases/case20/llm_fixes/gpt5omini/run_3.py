
import qiskit as qk
from qiskit import Aer

# get backend object
my_backend = Aer.get_backend("qasm_simulator")

# registers and circuits
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])                       # apply H to qubit 0 (mutates qc in-place)

# Z-basis measurement circuit (mutates measure_Z)
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate into X basis then measure in Z
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)                   # H before measurement maps X->Z
measure_X.measure(qr, cr)

# compose circuits: initial state qc followed by measurement circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute: pass the backend object (no quotes)
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# retrieve counts by index (0 -> first circuit, 1 -> second)
counts_Z = result_1.get_counts(0)
counts_X = result_1.get_counts(1)

print("Z counts:", counts_Z)
print("X counts:", counts_X)
