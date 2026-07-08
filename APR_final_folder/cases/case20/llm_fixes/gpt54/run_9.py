my_backend = Aer.get_backend("qasm_simulator")
  

  my_backend.run(circuits, shots=1000)
  

  measure_X.h(qr)
  measure_X.measure(qr, cr)
  

import qiskit as qk
from qiskit_aer import Aer

# Select simulator backend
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
measure_X.h(qr)              # rotate X basis to Z basis
measure_X.measure(qr, cr)

# Compose full test circuits
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run both circuits
job_1 = my_backend.run([test_Z, test_X], shots=1000)
result_1 = job_1.result()

# Retrieve counts
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Circuit test_Z:")
print(test_Z)
print("Counts Z:", counts_Z)

print("\nCircuit test_X:")
print(test_X)
print("Counts X:", counts_X)