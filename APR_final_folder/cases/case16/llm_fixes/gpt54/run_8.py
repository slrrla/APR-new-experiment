ghz.save_statevector()


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

# Registers
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Build GHZ circuit
ghz = QuantumCircuit(qr, cr)
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Save statevector BEFORE measurement
ghz.save_statevector()

# Measurement for classical readout
ghz.barrier(qr)
ghz.measure(qr, cr)

# Simulate
sim_backend = AerSimulator(method='statevector')
sim_result = sim_backend.run(ghz).result()

# Retrieve the saved pre-measurement statevector
statevector = sim_result.get_statevector(0)
print(statevector)

# Optional: draw circuit
print(ghz.draw())


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# State preparation circuit
ghz_sv = QuantumCircuit(5)
ghz_sv.h(0)
ghz_sv.cx(0, 1)
ghz_sv.cx(1, 2)
ghz_sv.cx(2, 3)
ghz_sv.cx(3, 4)
ghz_sv.save_statevector()

# Measurement circuit
ghz_meas = QuantumCircuit(5, 5)
ghz_meas.h(0)
ghz_meas.cx(0, 1)
ghz_meas.cx(1, 2)
ghz_meas.cx(2, 3)
ghz_meas.cx(3, 4)
ghz_meas.measure(range(5), range(5))

# Simulators
sv_backend = AerSimulator(method='statevector')
qasm_backend = AerSimulator()

# Run statevector simulation
sv_result = sv_backend.run(ghz_sv).result()
print("Statevector:")
print(sv_result.get_statevector(0))

# Run measurement simulation
meas_result = qasm_backend.run(ghz_meas, shots=1024).result()
print("Counts:")
print(meas_result.get_counts())