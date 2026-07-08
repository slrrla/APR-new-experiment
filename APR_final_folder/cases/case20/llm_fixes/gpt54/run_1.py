import qiskit as qk

try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

my_backend = Aer.get_backend("qasm_simulator")

qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")

# Base preparation circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
test_Z = qc.copy()
test_Z.measure(qr, cr)

# X-basis measurement circuit
test_X = qc.copy()
test_X.h(qr)          # change basis from X to Z before measuring
test_X.measure(qr, cr)

job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

print(result_1.get_counts(test_Z))
print(result_1.get_counts(test_X))
