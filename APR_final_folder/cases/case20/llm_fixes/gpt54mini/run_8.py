import qiskit as qk
from qiskit_aer import Aer

# Backend
backend = Aer.get_backend("qasm_simulator")

# Registers and base circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")
qc = qk.QuantumCircuit(qr, cr)

# Prepare a state: example puts qubit 0 into |+>
qc.h(qr[0])

# Z-basis measurement circuit
measure_z = qk.QuantumCircuit(qr, cr)
measure_z.measure(qr, cr)

# X-basis measurement circuit: apply H before measuring in Z
measure_x = qk.QuantumCircuit(qr, cr)
measure_x.h(qr)
measure_x.measure(qr, cr)

# Compose full experiments
test_z = qc.compose(measure_z)
test_x = qc.compose(measure_x)

# Run both circuits
job = backend.run([test_z, test_x], shots=1000)
result = job.result()

# Print counts
print("Z-basis counts:", result.get_counts(test_z))
print("X-basis counts:", result.get_counts(test_x))