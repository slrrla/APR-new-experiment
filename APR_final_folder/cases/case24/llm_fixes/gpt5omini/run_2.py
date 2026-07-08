
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
circuit = QuantumCircuit(qr, cr)

# add a Hadamard on the first qubit (index 0)
circuit.h(qr[0])

# draw circuit (requires matplotlib for output='mpl')
circuit.draw(output='mpl')
