from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

# Create registers and circuit
qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

# Build 5-qubit GHZ state
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Save statevector BEFORE measurement
ghz.save_statevector()

# Then measure if desired
ghz.barrier(qr)
ghz.measure(qr, cr)

# Optional: print circuit
print(ghz.draw())

# Run on Aer statevector simulator
sim_backend = AerSimulator(method='statevector')
sim_result = sim_backend.run(ghz).result()

# Retrieve saved statevector
statevector = sim_result.get_statevector(ghz)
print(statevector)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

# State-preparation circuit
qr = QuantumRegister(5, 'qr')
ghz_state = QuantumCircuit(qr)

ghz_state.h(qr[0])
ghz_state.cx(qr[0], qr[1])
ghz_state.cx(qr[1], qr[2])
ghz_state.cx(qr[2], qr[3])
ghz_state.cx(qr[3], qr[4])
ghz_state.save_statevector()

# Simulate statevector
sim_backend = AerSimulator(method='statevector')
state_result = sim_backend.run(ghz_state).result()
print(state_result.get_statevector(ghz_state))

# Separate measured circuit
cr = ClassicalRegister(5, 'cr')
ghz_meas = QuantumCircuit(qr, cr)
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.measure(qr, cr)

print(ghz_meas.draw())