import qiskit
from qiskit import *
from qiskit import IBMQ

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# Draw the circuit
circuit.draw(output='mpl')

# Apply Hadamard gate to the first qubit in the quantum register
circuit.h(qr[0])