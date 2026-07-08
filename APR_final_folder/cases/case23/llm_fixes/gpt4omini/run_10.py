from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Initialize quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Apply a Hadamard gate to the first qubit
Qc.h(qr[0])

# Measure the qubits
Qc.measure(qr, cr)

# Output the initial state of the circuit
print('This is the modified circuit with Hadamard gate:')
print(Qc.draw(output='text'))