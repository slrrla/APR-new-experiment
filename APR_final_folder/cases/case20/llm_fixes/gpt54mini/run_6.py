job = backend.run(circuits, shots=...)
  

import qiskit as qk
from qiskit_aer import Aer

# Backend
my_backend = Aer.get_backend("qasm_simulator")

# Registers
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")

# Prepare a sample circuit
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate basis with H, then measure
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)
measure_X.measure(qr, cr)

# Compose full circuits
test_Z = qc.compose(measure_Z)
test_X = qc.compose(measure_X)

# Run simulation
job_1 = my_backend.run([test_Z, test_X], shots=1000)
result_1 = job_1.result()

# Get counts
counts_Z = result_1.get_counts(test_Z)
counts_X = result_1.get_counts(test_X)

print("Z-basis counts:", counts_Z)
print("X-basis counts:", counts_X)


  from qiskit_aer import Aer
  backend = Aer.get_backend("qasm_simulator")
  backend.run(...)