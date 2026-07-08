import qiskit as qk
from qiskit_aer import Aer

# Backend
my_backend = Aer.get_backend("qasm_simulator")

# Registers
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)

# Base circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: apply H before measuring
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)
measure_X.measure(qr, cr)

# Compose circuits correctly
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run both circuits on the simulator backend object
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

print("Z-basis counts:", result_1.get_counts(test_Z))
print("X-basis counts:", result_1.get_counts(test_X))
