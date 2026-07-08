import qiskit as qk
from qiskit import Aer, execute

# Backend
my_backend = Aer.get_backend("qasm_simulator")

# Registers and base circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)

# Prepare state
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit:
# apply H before measuring to convert X basis -> Z basis
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)
measure_X.measure(qr, cr)

# Compose circuits correctly
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Execute using the backend object
job_1 = execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# Get counts
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Z-basis counts:", counts_Z)
print("X-basis counts:", counts_X)
