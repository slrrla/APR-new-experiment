from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build GHZ circuit without measurement for statevector simulation
qr = QuantumRegister(5, 'qr')
ghz = QuantumCircuit(qr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Ask Aer to save the statevector
ghz.save_statevector()

sim_backend = AerSimulator(method='statevector')
t_ghz = transpile(ghz, sim_backend)

sim_result = sim_backend.run(t_ghz).result()

# Retrieve the saved statevector
statevector = sim_result.data(0)["statevector"]
print(statevector)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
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
t_ghz_meas = transpile(ghz_meas, sim_backend)
result = sim_backend.run(t_ghz_meas, shots=1024).result()

print(result.get_counts())