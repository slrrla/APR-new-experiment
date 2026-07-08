from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

# Build GHZ state circuit
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Circuit for statevector inspection
ghz_sv = QuantumCircuit(qr, name='ghz_statevector')
ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])
ghz_sv.save_statevector()

# Simulate statevector
sv_backend = AerSimulator(method='statevector')
t_sv = transpile(ghz_sv, sv_backend)
sv_result = sv_backend.run(t_sv).result()
statevector = sv_result.get_statevector(ghz_sv)

print("Statevector:")
print(statevector)

# Separate circuit for measurement
ghz_meas = QuantumCircuit(qr, cr, name='ghz_measure')
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.barrier(qr)
ghz_meas.measure(qr, cr)

# Simulate measurement counts
qasm_backend = AerSimulator()
t_meas = transpile(ghz_meas, qasm_backend)
meas_result = qasm_backend.run(t_meas, shots=1024).result()
counts = meas_result.get_counts(ghz_meas)

print("\nMeasurement counts:")
print(counts)

# Optional: draw the measured circuit
print("\nMeasured circuit:")
print(ghz_meas.draw())