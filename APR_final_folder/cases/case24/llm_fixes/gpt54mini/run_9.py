qr[0]


qr(0)


import qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, 'qr')
cr = ClassicalRegister(2, 'cr')
circuit = QuantumCircuit(qr, cr)

circuit.h(qr[0])

circuit.draw(output='mpl')