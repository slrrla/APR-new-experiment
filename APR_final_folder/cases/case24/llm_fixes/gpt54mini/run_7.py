import qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# Draw the circuit (optional)
circuit.draw(output='mpl')

# Apply Hadamard to the first qubit
circuit.h(qr[0])