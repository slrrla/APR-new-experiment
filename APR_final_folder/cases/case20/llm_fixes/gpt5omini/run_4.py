
import qiskit as qk
from qiskit import Aer

# get backend object
my_backend = Aer.get_backend("qasm_simulator")

# registers and base circuit
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)

# apply H on qubit 0 (mutates qc)
qc.h(qr[0])
print(qc)  # inspect the circuit itself

# Z-basis measurement circuit (measures both qubits in Z)
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)
print(measure_Z)

# X-basis measurement circuit (rotate to X basis then measure in Z)
measure_X = qk.QuantumCircuit(qr, cr)
# apply H to rotate X basis to Z basis on each qubit before measuring
measure_X.h(qr)
measure_X.measure(qr, cr)
print(measure_X)

# compose circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute: pass the backend object, not the string 'my_backend'
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# get counts (you can pass circuit object or its name)
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)
print("Z counts:", counts_Z)
print("X counts:", counts_X)
