import qiskit as qk

try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

my_backend = Aer.get_backend("qasm_simulator")

qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")

qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr[0])
measure_X.measure(qr, cr)

test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

print(result_1.get_counts(test_Z))
print(result_1.get_counts(test_X))
