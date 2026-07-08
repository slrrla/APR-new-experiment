import qiskit as qk

try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

# Backend object
my_backend = Aer.get_backend("qasm_simulator")

# Base circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)
measure_X.measure(qr, cr)

# Compose circuits
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Execute using the backend object, not a string
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

print(result_1.get_counts(test_Z))
print(result_1.get_counts(test_X))
