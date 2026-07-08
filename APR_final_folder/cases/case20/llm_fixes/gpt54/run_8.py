my_backend.run([test_Z, test_X], shots=1000)
  

import qiskit as qk
from qiskit_aer import Aer

# Backend
my_backend = Aer.get_backend("qasm_simulator")

# Registers and state-preparation circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)

# Prepare state
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)          # rotate X basis to Z basis before measurement
measure_X.measure(qr, cr)

# Combine preparation + measurement
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Execute
job = my_backend.run([test_Z, test_X], shots=1000)
result = job.result()

# Results
counts_Z = result.get_counts(test_Z)
counts_X = result.get_counts(test_X)

print("Circuit for Z measurement:")
print(test_Z)
print("Counts Z:", counts_Z)

print("\nCircuit for X measurement:")
print(test_X)
print("Counts X:", counts_X)


  from qiskit_aer import Aer