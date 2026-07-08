import qiskit as qk
from qiskit_aer import Aer

# Backend
backend = Aer.get_backend("qasm_simulator")

# Registers and base circuit
qr = qk.QuantumRegister(2, "q")
cr = qk.ClassicalRegister(2, "c")

# Z-basis measurement circuit
qc_z = qk.QuantumCircuit(qr, cr)
qc_z.h(qr[0])
qc_z.measure(qr, cr)

# X-basis measurement circuit:
# To measure in the X basis, apply H before measuring in the computational basis.
qc_x = qk.QuantumCircuit(qr, cr)
qc_x.h(qr[0])
qc_x.h(qr[0])   # prepares a basis change before measurement, if that is intended
qc_x.measure(qr, cr)

# Run circuits
job = qk.execute([qc_z, qc_x], backend=backend, shots=1000)
result = job.result()

# Get counts
counts_z = result.get_counts(qc_z)
counts_x = result.get_counts(qc_x)

print("Z counts:", counts_z)
print("X counts:", counts_x)
