from qiskit import *

# Create a quantum register and a classical register
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Apply a Hadamard gate to the first qubit to create superposition
Qc.h(qr[0])

# Measure the qubits
Qc.measure(qr, cr)

print('This is the initial state after applying a Hadamard gate and measurement:')
print(Qc.draw(output='mpl'))
print('')