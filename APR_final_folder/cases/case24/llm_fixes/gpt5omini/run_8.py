import qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, IBMQ

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# apply Hadamard to the first qubit (index 0)
circuit.h(qr[0])

# draw circuit (in a notebook, use output='mpl' and an appropriate frontend)
circuit.draw(output='mpl')
