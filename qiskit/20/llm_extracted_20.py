import qiskit as qk
from qiskit import Aer

my_backend = Aer.get_backend("qasm_simulator")
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)
measure_X = qk.QuantumCircuit(qr, cr)
test_Z = qc + measure_Z
test_X = qc + measure_X

# Use my_backend object instead of a string
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()
counts_Z = result_1.get_counts(test_Z)
