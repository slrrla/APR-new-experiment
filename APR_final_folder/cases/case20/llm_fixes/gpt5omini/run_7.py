
import qiskit as qk
from qiskit import Aer

# get backend object (qasm_simulator / aer_simulator depending on your install)
backend = Aer.get_backend("qasm_simulator")  # returns a backend object

# registers and base circuit
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])               # applies H in-place; no need to print its return value

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate X to Z with H, then measure
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)           # rotate X-basis states into Z basis
measure_X.measure(qr, cr)

# combine circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute: pass the backend object, not the variable name as a string
job = qk.execute([test_Z, test_X], backend=backend, shots=1000)
result = job.result()

# fetch counts
counts_Z = result.get_counts(test_Z)
counts_X = result.get_counts(test_X)

print("Z-basis counts:", counts_Z)
print("X-basis counts:", counts_X)
