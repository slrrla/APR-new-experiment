
import qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
circuit = QuantumCircuit(qr, cr)

# apply Hadamard to the first qubit (index 0) using indexing
circuit.h(qr[0])

# Draw (requires matplotlib if output='mpl'; otherwise use text)
circuit.draw(output='mpl')
