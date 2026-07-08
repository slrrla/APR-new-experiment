from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

# Build GHZ circuit without measurements for statevector simulation
qr = QuantumRegister(5, 'qr')
ghz = QuantumCircuit(qr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Save and simulate statevector
ghz.save_statevector()
sim_backend = AerSimulator(method='statevector')
sim_result = sim_backend.run(ghz).result()

statevector = sim_result.get_statevector()
print(statevector)

# If you also want measurement statistics, use a separate circuit:
cr = ClassicalRegister(5, 'cr')
ghz_meas = QuantumCircuit(qr, cr)
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.measure(qr, cr)

counts = AerSimulator().run(ghz_meas, shots=1024).result().get_counts()
print(counts)