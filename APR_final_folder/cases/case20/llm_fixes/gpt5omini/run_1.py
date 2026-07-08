
import qiskit as qk
from qiskit import Aer

# get backend object
my_backend = Aer.get_backend("qasm_simulator")

qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# prepare initial circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])            # do not print this — it modifies qc in-place

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: apply H before measurement to rotate X->Z
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)        # rotate X basis into Z
measure_X.measure(qr, cr)

# combine preparation + measurement
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute: pass the backend object, not a string literal
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# get counts (by circuit object)
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Z-basis counts:", counts_Z)
print("X-basis counts:", counts_X)
