from qiskit import *

qr = QuantumRegister(2)
cr = ClassicalRegister(2)

Qc = QuantumCircuit(qr, cr)

# Adding a Hadamard gate on the first qubit
Qc.h(qr[0])

# Adding a measurement operation
Qc.measure(qr, cr)

print('This is the initial state after applying a Hadamard gate and measurement')
print(Qc.draw(output='mpl'))
print('')