
import qiskit as qk
from qiskit import Aer

# obtain backend object
my_backend = Aer.get_backend("qasm_simulator")  # or "aer_simulator" / AerSimulator() depending on your Qiskit version

# create registers and circuits
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)

# apply gates (methods mutate circuit in-place; do not print their return value)
qc.h(qr[0])

# measurement circuits (measurements also mutate the circuit)
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

measure_X = qk.QuantumCircuit(qr, cr)
# If you intended an X-basis measurement, you'd add Hadamards before measuring:
# measure_X.h(qr); measure_X.measure(qr, cr)

# concatenate circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute: pass the backend object (not the string name of the variable)
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# retrieve counts for the first circuit
counts_test_Z = result_1.get_counts(0)
print(counts_test_Z)
