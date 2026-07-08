from qiskit import *

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Initialize quantum circuit
Qc = QuantumCircuit(qr, cr)

# Display the initial state of the circuit in text format
print('This is the initial state')
print(Qc.draw(output='text'))
print('')