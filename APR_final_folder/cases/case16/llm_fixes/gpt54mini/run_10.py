from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

# Build GHZ circuit
qr = QuantumRegister(5, 'qr')
ghz = QuantumCircuit(qr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Save the statevector BEFORE measurement
ghz.save_statevector()

# Simulate the statevector
sim_backend = AerSimulator(method='statevector')
sim_result = sim_backend.run(ghz).result()

print(sim_result.get_statevector(ghz))


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz_meas = QuantumCircuit(qr, cr)

ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.measure(qr, cr)

sim_backend = AerSimulator()
result = sim_backend.run(ghz_meas, shots=1024).result()
print(result.get_counts())