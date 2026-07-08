import qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, name='qr')
cr = ClassicalRegister(2, name='cr')
circuit = QuantumCircuit(qr, cr)

circuit.h(qr[0])

# Optional: draw the circuit
print(circuit.draw())