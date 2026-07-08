import qiskit
from qiskit import *
from qiskit import IBMQ

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# Draw the circuit (uncomment this line if you want to visualize the circuit)
# circuit.draw(output='mpl')

circuit.h(qr[0])  # Corrected from qr(0) to qr[0]