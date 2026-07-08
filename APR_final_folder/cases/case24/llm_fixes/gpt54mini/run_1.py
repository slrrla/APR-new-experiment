import qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# circuit.draw(output='mpl')  # works only in environments with matplotlib support
circuit.h(qr[0])
