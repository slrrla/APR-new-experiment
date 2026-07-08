import qiskit
from qiskit import *
from qiskit import IBMQ

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# Draw the circuit (optional visualization)
circuit.draw(output='mpl')

# Apply Hadamard gate to the first qubit
circuit.h(qr[0])