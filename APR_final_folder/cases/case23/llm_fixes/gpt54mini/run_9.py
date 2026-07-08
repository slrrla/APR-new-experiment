from qiskit import *

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Apply a Hadamard gate to the first qubit
Qc.h(qr[0])

# Add measurement to the classical register
Qc.measure(qr, cr)

# Print the initial state of the circuit
print('This is the initial state')
print(Qc.draw(output='mpl'))
print('')