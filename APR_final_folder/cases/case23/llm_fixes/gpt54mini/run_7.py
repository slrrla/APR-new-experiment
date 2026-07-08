from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Add a Hadamard gate to the first qubit
Qc.h(qr[0])

# Add a measurement operation
Qc.measure(qr, cr)

print('This is the initial state of the circuit:')
print(Qc.draw(output='text'))  # Use 'text' output for compatibility with environments without matplotlib
print('')