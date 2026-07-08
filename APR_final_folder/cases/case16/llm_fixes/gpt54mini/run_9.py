from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

# Build GHZ circuit for statevector simulation (no measurements)
qr = QuantumRegister(5, 'qr')
ghz_sv = QuantumCircuit(qr)

ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])

# Save and simulate statevector
ghz_sv.save_statevector()
sim_backend = AerSimulator(method='statevector')
result = sim_backend.run(ghz_sv).result()

print(result.data(0)['statevector'])

# Optional: separate circuit for measurements
cr = ClassicalRegister(5, 'cr')
ghz_meas = QuantumCircuit(qr, cr)
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.barrier()
ghz_meas.measure(qr, cr)

# If you want counts:
# counts_backend = AerSimulator()
# counts_result = counts_backend.run(ghz_meas, shots=1024).result()
# print(counts_result.get_counts())