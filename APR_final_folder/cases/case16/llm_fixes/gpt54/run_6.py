from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

# Registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Circuit for statevector
ghz_sv = QuantumCircuit(qr, cr)

ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])

# Save statevector BEFORE measurement
ghz_sv.save_statevector()

# Simulate statevector
sv_backend = AerSimulator(method='statevector')
sv_result = sv_backend.run(transpile(ghz_sv, sv_backend)).result()
statevector = sv_result.get_statevector()

print("Statevector:")
print(statevector)

# Separate circuit for measurement
ghz_meas = QuantumCircuit(qr, cr)

ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.barrier(qr)
ghz_meas.measure(qr, cr)

# Simulate measurement counts
meas_backend = AerSimulator()
meas_result = meas_backend.run(transpile(ghz_meas, meas_backend), shots=1024).result()
counts = meas_result.get_counts()

print("Measurement counts:")
print(counts)