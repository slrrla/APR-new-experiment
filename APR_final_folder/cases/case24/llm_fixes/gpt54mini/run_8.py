from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, name='qr')
cr = ClassicalRegister(2, name='cr')
circuit = QuantumCircuit(qr, cr)

# Draw the empty circuit if desired
circuit.draw(output='mpl')

# Apply Hadamard gate to the first qubit
circuit.h(qr[0])