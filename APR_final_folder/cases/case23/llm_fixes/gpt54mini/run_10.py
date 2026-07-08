from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# Initialize a quantum register with 2 qubits and a classical register with 2 bits
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit using the registers
Qc = QuantumCircuit(qr, cr)

# Print the initial state of the quantum circuit
print('This is the initial state')
print(Qc.draw(output='text'))  # Use 'text' if 'mpl' drawing is not needed or if Matplotlib is not installed
print('')