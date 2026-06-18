import qiskit as qk
from qiskit import Aer

# get backend object
my_backend = Aer.get_backend("qasm_simulator")

# registers and base circuit
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr, cr)

# apply H on qubit 0 (do not print the return value)
qc.h(qr[0])
print(qc)  # show the circuit structure

# Z-basis measurement circuit
measure_Z = qk.QuantumCircuit(qr, cr)
measure_Z.measure(qr, cr)

# X-basis measurement circuit: rotate to X-basis then measure Z
measure_X = qk.QuantumCircuit(qr, cr)
measure_X.h(qr)        # rotate X->Z
measure_X.measure(qr, cr)

# combined circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute using the backend object (not the string 'my_backend')
job_1 = qk.execute([test_Z, test_X], backend=my_backend, shots=1000)
result_1 = job_1.result()

# retrieve counts for each circuit
print("Z-basis counts:", result_1.get_counts(test_Z))
print("X-basis counts:", result_1.get_counts(test_X))
