import qiskit as qk
from qiskit_aer import Aer

backend = Aer.get_backend("qasm_simulator")

qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")

# Prepare a state
qc = qk.QuantumCircuit(qr, cr)
qc.h(qr[0])

# Z-basis measurement circuit
measure_z = qk.QuantumCircuit(qr, cr)
measure_z.measure(qr, cr)

# X-basis measurement circuit: apply H before measuring
measure_x = qk.QuantumCircuit(qr, cr)
measure_x.h(qr)
measure_x.measure(qr, cr)

# Combine circuits correctly
test_z = qc.compose(measure_z)
test_x = qc.compose(measure_x)

# Execute using the backend object
job = qk.execute([test_z, test_x], backend=backend, shots=1000)
result = job.result()

print(result.get_counts(test_z))
print(result.get_counts(test_x))
