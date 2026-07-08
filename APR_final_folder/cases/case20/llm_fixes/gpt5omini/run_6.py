
import qiskit as qk
from qiskit import Aer

# obtain backend object
my_backend = Aer.get_backend("qasm_simulator")  # or "aer_simulator" depending on your Aer version

# registers and base circuit
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)

# apply H on qubit 0 (do not print the return value)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit (apply H then measure)
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)          # rotate X -> Z basis
measure_X.measure(qr, cr)

# combine base circuit with measurement portions
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute: pass the backend object (no quotes)
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# get counts for the first circuit (or pass test_Z)
counts_Z = result_1.get_counts(test_Z)
print(counts_Z)
