from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.quantum_info import Statevector

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

# Circuit for statevector inspection: no measurement
ghz_state = QuantumCircuit(qr)
ghz_state.h(qr[0])
ghz_state.cx(qr[0], qr[1])
ghz_state.cx(qr[1], qr[2])
ghz_state.cx(qr[2], qr[3])
ghz_state.cx(qr[3], qr[4])

sv = Statevector.from_instruction(ghz_state)
print(sv)

# Separate circuit for measurement
ghz_meas = QuantumCircuit(qr, cr)
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.barrier(qr)
ghz_meas.measure(qr, cr)

print(ghz_meas.draw())
