from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, transpile, assemble, execute

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Apply a Hadamard gate to the first qubit
Qc.h(qr[0])

# Measure the qubits
Qc.measure(qr, cr)

print('This is the initial state after applying Hadamard and measuring:')
print(Qc.draw(output='mpl'))
print('')