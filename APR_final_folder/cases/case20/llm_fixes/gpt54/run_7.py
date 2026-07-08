job = my_backend.run([...], shots=1000)
  

import qiskit as qk
from qiskit_aer import Aer

# Backend
my_backend = Aer.get_backend("qasm_simulator")

# Registers
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")

# State-preparation circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)          # change basis from X to Z
measure_X.measure(qr, cr)

# Compose full circuits
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run
job = my_backend.run([test_Z, test_X], shots=1000)
result = job.result()

# Results
print("Z-basis counts:", result.get_counts(test_Z))
print("X-basis counts:", result.get_counts(test_X))