
import qiskit as qk
from qiskit import Aer

# get backend object
my_backend = Aer.get_backend("qasm_simulator")

# registers and initial circuit
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])                # in-place; no need to print

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement: rotate to X basis, then measure in Z
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)           # rotate to X-basis
measure_X.measure(qr, cr)

# combine
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute with the backend object (not the variable name string)
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# get counts (use circuit object, name, or index)
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Z counts:", counts_Z)
print("X counts:", counts_X)
