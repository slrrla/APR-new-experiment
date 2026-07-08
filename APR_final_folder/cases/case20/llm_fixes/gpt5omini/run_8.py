
import qiskit as qk
from qiskit import Aer

# backend object
my_backend = Aer.get_backend("qasm_simulator")

# registers and preparation circuit
qr = qk.QuantumRegister(2, 'q')
cr = qk.ClassicalRegister(2, 'c')
qc = qk.QuantumCircuit(qr, cr, name='prep')
qc.h(qr[0])  # apply H on qubit 0 (in-place, returns None)

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr, name='measure_Z')
measure_Z.measure(qr, cr)

# X-basis measurement circuit (rotate X basis into Z then measure)
measure_X = qk.QuantumCircuit(qr, cr, name='measure_X')
measure_X.h(qr)          # apply H to convert X-basis to Z-basis
measure_X.measure(qr, cr)

# compose the full circuits
test_Z = qc + measure_Z
test_X = qc + measure_X
test_Z.name = 'test_Z'
test_X.name = 'test_X'

# execute using the backend object (not the variable name string)
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# retrieve counts by circuit name (or by index 0/1)
counts_Z = result_1.get_counts('test_Z')
counts_X = result_1.get_counts('test_X')
print(counts_Z)
print(counts_X)
