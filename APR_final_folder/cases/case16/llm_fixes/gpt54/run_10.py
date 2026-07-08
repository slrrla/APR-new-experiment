from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build GHZ state circuit
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Circuit for statevector simulation (no measurement)
ghz_sv = QuantumCircuit(qr, name="ghz_statevector")
ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])
ghz_sv.save_statevector()

# Run statevector simulation
sv_backend = AerSimulator(method='statevector')
t_sv = transpile(ghz_sv, sv_backend)
sv_result = sv_backend.run(t_sv).result()
print("Statevector:")
print(sv_result.get_statevector())

# Separate circuit for measurement/counts
ghz_meas = QuantumCircuit(qr, cr, name="ghz_measure")
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.barrier(qr)
ghz_meas.measure(qr, cr)

# Run shot-based simulation
qasm_backend = AerSimulator()
t_meas = transpile(ghz_meas, qasm_backend)
meas_result = qasm_backend.run(t_meas, shots=1024).result()
counts = meas_result.get_counts()
print("Measurement counts:")
print(counts)


  ghz.save_statevector()
  ghz.measure(qr, cr)