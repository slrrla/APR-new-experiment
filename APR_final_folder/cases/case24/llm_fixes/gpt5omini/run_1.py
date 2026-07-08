
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, IBMQ
qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)
# draw with matplotlib in a notebook; otherwise use output='text'
circuit.draw(output='mpl')
circuit.h(qr[0])
