from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
circuit = QuantumCircuit(qr, cr)

# apply H to the first qubit using indexing, not calling
circuit.h(qr[0])

# draw (requires matplotlib if using output='mpl')
circuit.draw(output='mpl')
