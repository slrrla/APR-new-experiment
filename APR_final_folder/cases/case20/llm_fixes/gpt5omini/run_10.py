
import qiskit as qk
from qiskit import Aer

# get backend object
my_backend = Aer.get_backend("qasm_simulator")

# registers and state preparation
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])                # apply H to qubit 0

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate to X basis then measure
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)           # basis change for X measurement
measure_X.measure(qr, cr)

# combine state-prep and measurement
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute on the backend object (no quotes)
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# get counts for the Z-measured circuit
print(result_1.get_counts(test_Z))
